"""Conservative repair of clearly malformed player state.

[ES]
Para qué sirve: arreglar datos propios del héroe que impiden seguir jugando, sin alterar progreso válido.
Documento de diseño: diseno/01-plataforma/mapa-de-impacto.md · M20
Módulo: M20 Administración y telemetría
Depende de: M2 Héroe, M4 Equipo e inventario, M5 Combate y M14 Oficios.
Lo usan: GameService.act() y GameService.text() mediante /desatascar y /unstuck.
Eventos que publica/escucha: los mismos del cierre normal de combate; no agrega eventos.
Datos de los que es dueño: ninguno; solo repara campos claramente inválidos del héroe propio.
Reglas que nunca se rompen: no borra progreso, caídos ni juramentos; no altera temporizadores válidos.
Si cambias esto, revisa: _load, _settle, _end_combat, ambos idiomas y tests/test_unstuck.py.
Pruebas: tests/test_unstuck.py.
"""

from __future__ import annotations

import math
from typing import Any

from engine.classes import ensure_talents
from engine.hero import Hero, hero_stats, xp_for_level
from engine.messaging import Action, View


class UnstuckMixin:
    """Repair only corruption that has an unambiguous, non-destructive correction.

    [ES]
    Qué hace: repara lo seguro antes de que el servicio lea temporizadores o estadísticas.
    La usa: GameService para /desatascar y /unstuck.
    Si cambia, afecta: la recuperación de fichas propias y el cierre normal de combates.
    """

    @staticmethod
    def _unstuck_is_number(value: Any) -> bool:
        """Accept only finite numeric values. [ES] Qué hace: descarta valores numéricos no finitos o booleanos."""
        return type(value) is int or (type(value) is float and math.isfinite(value))

    def _unstuck_preflight(self, account_id: str, data: Any) -> dict[str, Any] | None:
        """Return a report when a stored hero must not be loaded or saved by this command.

        [ES] Qué hace: frena la carga si la ficha, el juramento o el combate no se pueden leer de forma segura.
        La llama: act() antes de _load().
        """
        report: dict[str, Any] = {"fixed": [], "unfixable": [], "details": [], "short_circuit": True}
        if not isinstance(data, dict):
            report["unfixable"].append(self.texts.t("unstuck.issue_record"))
            return report

        oath = data.get("oath", {})
        if not isinstance(oath, dict):
            report["unfixable"].append(self.texts.t("unstuck.issue_oath"))
            return report
        fell = oath.get("fell")
        if fell is not None and fell is not False and fell != 0:
            if self._unstuck_is_number(fell):
                report["unfixable"].append(self.texts.t("unstuck.issue_fallen"))
            else:
                report["unfixable"].append(self.texts.t("unstuck.issue_oath"))
            return report

        class_id = data.get("class_id")
        if not isinstance(class_id, str) or class_id not in self.content.classes:
            report["unfixable"].append(self.texts.t("unstuck.issue_class"))
            return report
        if data.get("id") != account_id or not isinstance(data.get("name"), str):
            report["unfixable"].append(self.texts.t("unstuck.issue_record"))
            return report

        load_types = {
            "talents": dict, "unlocked": list, "explored": list,
            "professions": dict, "learned": list, "recipe_books": list, "book_gifts": list,
            "map_scrolls": list, "backpack": dict, "gear": dict, "gear_wear": dict, "bag_wear": dict,
            "belt": dict, "spec_xp": dict, "prof_specs": dict, "options": dict, "story": dict,
            "factions": dict, "journal": list, "guide": dict, "gear_signatures": dict,
            "gear_enchants": dict, "combo_shapes": list, "charted": list, "hybrid": dict,
            "profiles": dict, "guardians": dict, "titles": list, "prof_titles": dict, "prof_bags": list,
        }
        for field, expected in load_types.items():
            if field in data and not isinstance(data[field], expected):
                report["unfixable"].append(self.texts.t("unstuck.issue_record"))
                return report
        string_lists = ("unlocked", "bar", "explored", "learned", "recipe_books", "book_gifts", "combo_shapes", "charted")
        if any(not isinstance(value, str) for field in string_lists for value in data.get(field, [])):
            report["unfixable"].append(self.texts.t("unstuck.issue_record"))
            return report
        if "energy_version" in data and type(data["energy_version"]) is not int:
            report["unfixable"].append(self.texts.t("unstuck.issue_record"))
            return report
        if "level" in data and type(data["level"]) is not int:
            report["unfixable"].append(self.texts.t("unstuck.issue_level"))
            return report
        if "points" in data and type(data["points"]) is not int:
            report["unfixable"].append(self.texts.t("unstuck.issue_record"))
            return report
        if any(type(value) is not int for value in data.get("talents", {}).values()):
            report["unfixable"].append(self.texts.t("unstuck.issue_record"))
            return report
        for field in ("energy", "energy_max"):
            if field in data and not self._unstuck_is_number(data[field]):
                issue = "unstuck.issue_energy" if field == "energy" else "unstuck.issue_record"
                report["unfixable"].append(self.texts.t(issue))
                return report
        if "hp" in data and not self._unstuck_is_number(data["hp"]):
            report["unfixable"].append(self.texts.t("unstuck.issue_vitals"))
            return report
        if "xp_boost_until" in data and not self._unstuck_is_number(data["xp_boost_until"]):
            report["unfixable"].append(self.texts.t("unstuck.issue_record"))
            return report
        if data.get("camp") is not None and not isinstance(data["camp"], str):
            report["unfixable"].append(self.texts.t("unstuck.issue_record"))
            return report
        counters = (
            "xp", "gold", "bags", "chests", "gems", "kills", "merit", "zones_discovered",
            "cards", "tutorial", "points", "class_changes",
        )
        if any(field in data and type(data[field]) is not int for field in counters):
            report["unfixable"].append(self.texts.t("unstuck.issue_record"))
            return report
        if any(not self._unstuck_is_number(value) for value in data.get("professions", {}).values()):
            report["unfixable"].append(self.texts.t("unstuck.issue_record"))
            return report
        if any(not self._unstuck_is_number(value) for value in data.get("spec_xp", {}).values()):
            report["unfixable"].append(self.texts.t("unstuck.issue_record"))
            return report
        if any(not isinstance(specs, list) for specs in data.get("prof_specs", {}).values()):
            report["unfixable"].append(self.texts.t("unstuck.issue_record"))
            return report
        if any(not isinstance(spec, str) for specs in data.get("prof_specs", {}).values() for spec in specs):
            report["unfixable"].append(self.texts.t("unstuck.issue_record"))
            return report
        for field in ("backpack", "belt"):
            if any(not self._unstuck_is_number(quantity) for quantity in data.get(field, {}).values()):
                report["unfixable"].append(self.texts.t("unstuck.issue_record"))
                return report
        stored_hero = Hero.from_dict(data)
        if not self._unstuck_equipment_safe(stored_hero):
            report["unfixable"].append(self.texts.t("unstuck.issue_equipment"))
            return report
        combat = self.store.get("combat", account_id)
        if combat is not None and not self._unstuck_combat_closable(combat):
            report["unfixable"].append(self.texts.t("unstuck.issue_combat"))
            return report
        return None

    def _unstuck_wear_record_valid(self, record: Any, item_id: str) -> bool:
        """Validate one durability record without repairing it. [ES] Qué hace: evita usar registros de desgaste incompletos."""
        return (
            isinstance(record, dict)
            and record.get("id") == item_id
            and self._unstuck_is_number(record.get("cur"))
            and self._unstuck_is_number(record.get("max"))
            and record["max"] > 0
            and 0 <= record["cur"] <= record["max"]
            and type(record.get("rep")) is int
            and record["rep"] >= 0
        )

    def _unstuck_equipment_safe(self, hero: Hero) -> bool:
        """Check that gear/wear records are coherent before deriving stats or closing a fight.

        [ES] Qué hace: comprueba que equipo, cinturón y desgaste coincidan; nunca los modifica.
        La llama: _unstuck_preflight() y _unstuck_repair_pre().
        """
        if not all(isinstance(value, dict) for value in (
            hero.gear, hero.gear_wear, hero.backpack, hero.belt, hero.bag_wear, hero.gear_enchants,
        )):
            return False
        for slot, item_id in hero.gear.items():
            if not isinstance(item_id, str) or self.content.items.get(item_id, {}).get("kind") != "gear":
                return False
            record = hero.gear_wear.get(slot)
            if record is not None and not self._unstuck_wear_record_valid(record, item_id):
                return False
        if any(slot not in hero.gear for slot in hero.gear_wear):
            return False
        if any(
            not isinstance(item_id, str)
            or not isinstance(record, dict)
            or not isinstance(record.get("id"), str)
            or not self._unstuck_is_number(record.get("value"))
            for item_id, record in hero.gear_enchants.items()
        ):
            return False
        for item_id, item in hero.belt.items():
            if not isinstance(item_id, str) or not self.content.items.get(item_id, {}).get("belt"):
                return False
        for item_id, records in hero.bag_wear.items():
            if not isinstance(records, list) or not isinstance(item_id, str):
                return False
            if self.content.items.get(item_id, {}).get("kind") != "gear":
                return False
            quantity = hero.backpack.get(item_id, 0)
            if not self._unstuck_is_number(quantity) or len(records) > max(0, quantity):
                return False
            if any(not self._unstuck_wear_record_valid(record, item_id) for record in records):
                return False
        return True

    def _unstuck_repair_pre(self, hero: Hero, account_id: str) -> dict[str, Any]:
        """Repair malformed state before _settle() or _kit() can read it.

        [ES] Qué hace: corrige solo valores inequívocos y devuelve lo que no pudo tocar.
        La llama: act() inmediatamente después de _load().
        """
        report: dict[str, Any] = {"fixed": [], "unfixable": [], "details": [], "short_circuit": False}
        now = self.clock.now()
        equipment_safe = self._unstuck_equipment_safe(hero)
        if not equipment_safe:
            report["unfixable"].append(self.texts.t("unstuck.issue_equipment"))
            report["short_circuit"] = True
            return report

        combat = self.store.get("combat", hero.id)
        if combat is not None and not self._unstuck_combat_closable(combat):
            report["unfixable"].append(self.texts.t("unstuck.issue_combat"))
            report["short_circuit"] = True
            return report

        activity = hero.activity
        if activity is not None:
            valid_until = (
                isinstance(activity, dict)
                and isinstance(activity.get("until"), (int, float))
                and self._unstuck_is_number(activity["until"])
            )
            kind = activity.get("kind") if isinstance(activity, dict) else None
            valid_kind = isinstance(kind, str) and kind in {"travel", "rest", "explore", "gather", "hunt"}
            valid_to = (
                kind != "travel"
                or isinstance(activity.get("to"), (list, tuple))
                and len(activity["to"]) == 2
                and all(type(value) is int for value in activity["to"])
            ) if isinstance(activity, dict) else False
            if not valid_until or not valid_kind or not valid_to:
                hero.activity = None
                report["fixed"].append(self.texts.t("unstuck.fix_activity"))
            elif activity["until"] > now:
                report["unfixable"].append(self.texts.t("unstuck.issue_active_activity"))

        flags_cleared = False
        for flag in ("oath_confirm", "camp_naming", "dudas_open", "market_open", "corder_open", "feedback_open"):
            if self.store.get(flag, account_id) is not None:
                self.store.delete(flag, account_id)
                flags_cleared = True
        if flags_cleared:
            report["fixed"].append(self.texts.t("unstuck.fix_flags"))

        max_level = int(self.content.balance["hero"]["max_level"])
        if type(hero.level) is int and not 1 <= hero.level <= max_level:
            if equipment_safe and self._unstuck_is_number(hero.hp):
                old_level = hero.level
                hero.level = min(max_level, max(1, old_level))
                hero.xp = xp_for_level(self.content.balance["hero"]["xp_formula"], hero.level)
                hero.points = max(0, hero.points + hero.level - old_level)
                ensure_talents(self.content.classes, self.content.balance, hero)
                max_hp = int(hero_stats(self._kit(hero), hero.level)["max_hp"])
                hero.hp = max_hp if hero.level > old_level else min(hero.hp, max_hp)
                report["fixed"].append(self.texts.t("unstuck.fix_level"))
            else:
                report["unfixable"].append(self.texts.t("unstuck.issue_level"))
        elif type(hero.level) is not int:
            report["unfixable"].append(self.texts.t("unstuck.issue_level"))

        counter_fields = (
            "xp", "gold", "bags", "chests", "gems", "kills", "merit", "zones_discovered",
            "cards", "tutorial", "points", "class_changes",
        )
        counters_fixed = False
        for field in counter_fields:
            value = getattr(hero, field)
            if self._unstuck_is_number(value) and value < 0:
                setattr(hero, field, 0)
                counters_fixed = True
        for profession, value in hero.professions.items():
            if self._unstuck_is_number(value) and value < 0:
                hero.professions[profession] = 0
                counters_fixed = True
        for talent, value in hero.talents.items():
            if value < 0:
                hero.talents[talent] = 0
                counters_fixed = True
        for spec, value in hero.spec_xp.items():
            if self._unstuck_is_number(value) and value < 0:
                hero.spec_xp[spec] = 0
                counters_fixed = True
        if counters_fixed:
            report["fixed"].append(self.texts.t("unstuck.fix_counters"))

        quantities_fixed = False
        for inventory in (hero.backpack, hero.belt):
            if isinstance(inventory, dict):
                for item_id, quantity in list(inventory.items()):
                    if self._unstuck_is_number(quantity) and quantity < 0:
                        inventory[item_id] = 0
                        quantities_fixed = True
        if quantities_fixed:
            report["fixed"].append(self.texts.t("unstuck.fix_quantities"))

        vital_fixed = False
        if self._unstuck_is_number(hero.hp):
            if hero.hp < 0:
                hero.hp = 1
                vital_fixed = True
            elif equipment_safe and type(hero.level) is int and hero.hp > hero_stats(self._kit(hero), hero.level)["max_hp"]:
                self._clamp_hp(hero)
                vital_fixed = True
        else:
            report["unfixable"].append(self.texts.t("unstuck.issue_vitals"))
        if equipment_safe and type(hero.level) is int and self._unstuck_is_number(hero.hp):
            max_hp = hero_stats(self._kit(hero), hero.level)["max_hp"]
            if hero.downed and hero.hp >= max_hp:
                hero.downed = False
                vital_fixed = True
        if vital_fixed:
            report["fixed"].append(self.texts.t("unstuck.fix_vitals"))

        timestamps_fixed = False
        for field in ("last_regen_at", "energy_at"):
            value = getattr(hero, field)
            if not self._unstuck_is_number(value) or value > now:
                setattr(hero, field, now)
                timestamps_fixed = True
        if timestamps_fixed:
            report["fixed"].append(self.texts.t("unstuck.fix_timestamps"))

        if self._unstuck_is_number(hero.energy) and hero.energy < 0:
            hero.energy = 0
            report["fixed"].append(self.texts.t("unstuck.fix_energy"))
        elif not self._unstuck_is_number(hero.energy):
            report["unfixable"].append(self.texts.t("unstuck.issue_energy"))

        current_energy_version = int(self.content.balance["energy"]["version"])
        if type(hero.energy_version) is int and hero.energy_version > current_energy_version:
            hero.energy_version = current_energy_version
            report["fixed"].append(self.texts.t("unstuck.fix_energy_version"))

        if self._unstuck_is_number(hero.invites) and hero.invites < 0:
            hero.invites = 0
            report["fixed"].append(self.texts.t("unstuck.fix_invites"))
        base_energy = int(self.content.balance["energy"]["max"])
        energy_cap = base_energy * int(self.content.balance["invite"]["cap_factor"])
        if (not self._unstuck_is_number(hero.energy_max)
                or hero.energy_max <= 0 or hero.energy_max > energy_cap):
            invites = hero.invites if self._unstuck_is_number(hero.invites) and hero.invites >= 0 else 0
            hero.energy_max = min(energy_cap, base_energy + max(0, invites))
            report["fixed"].append(self.texts.t("unstuck.fix_energy_max"))

        if type(hero.x) is not int or type(hero.y) is not int:
            home = hero.home
            if not isinstance(home, (list, tuple)) or len(home) != 2 or any(type(value) is not int for value in home):
                home = (0, 0)
            hero.x, hero.y = home
            report["fixed"].append(self.texts.t("unstuck.fix_coordinates"))

        if not isinstance(hero.known, list):
            hero.known = []
            report["fixed"].append(self.texts.t("unstuck.fix_known"))
        current_zone = f"{hero.x}:{hero.y}"
        if current_zone not in hero.known:
            hero.known.append(current_zone)
            report["fixed"].append(self.texts.t("unstuck.fix_known"))

        if not isinstance(hero.exploration, dict):
            hero.exploration = {}
            report["fixed"].append(self.texts.t("unstuck.fix_exploration"))
        exploration_fixed = False
        for zone, value in list(hero.exploration.items()):
            if not self._unstuck_is_number(value):
                hero.exploration[zone] = 0
                exploration_fixed = True
            else:
                bounded = min(100, max(0, value))
                if bounded != value:
                    hero.exploration[zone] = bounded
                    exploration_fixed = True
        if exploration_fixed:
            report["fixed"].append(self.texts.t("unstuck.fix_exploration"))

        if combat is not None:
            ended = self._end_combat(hero, combat)
            report["fixed"].append(self.texts.t("unstuck.fix_combat"))
            report["details"].extend(ended.body)

        return report

    def _unstuck_combat_closable(self, state: Any) -> bool:
        """Require the minimum known combat shape before invoking the normal settlement path.

        [ES] Qué hace: permite cerrar solo un resultado guardado que pueda pasar por _end_combat().
        La llama: _unstuck_preflight() y _unstuck_repair_pre().
        """
        if not isinstance(state, dict) or state.get("outcome") not in ("victory", "defeat", "fled"):
            return False
        enemy = state.get("enemy")
        if (not isinstance(enemy, dict) or not isinstance(enemy.get("id"), str)
                or enemy["id"] not in self.content.enemies):
            return False
        if type(enemy.get("level")) is not int or enemy["level"] < 1:
            return False
        if type(state.get("seed")) is not int or type(state.get("draws")) is not int or state["draws"] < 0:
            return False
        if not isinstance(state.get("log"), list) or any(not isinstance(line, str) for line in state["log"]):
            return False
        if not isinstance(state.get("hero"), dict):
            return False
        return True

    def _unstuck_view(self, hero: Hero | None, report: dict[str, Any]) -> View:
        """Build the repair summary, keeping every player-facing string in the locale files.

        [ES] Qué hace: muestra los cambios y lo que requiere revisión, con los botones compartidos del motor.
        La llama: act() al resolver /desatascar o /unstuck.
        """
        t = self.texts
        fixed = report["fixed"]
        unfixable = report["unfixable"]
        body: list[str] = []
        if fixed:
            body.append(t.t("unstuck.fixed_heading", count=len(fixed)))
            body.extend(t.t("unstuck.fixed_item", item=line) for line in fixed)
        if unfixable:
            body.append(t.t("unstuck.unfixable_heading", count=len(unfixable)))
            body.extend(t.t("unstuck.unfixable_item", item=line) for line in unfixable)
        if not body:
            body.append(t.t("unstuck.ok"))
        body.extend(report.get("details", []))
        return View(
            kind="unstuck",
            title=t.t("unstuck.title"),
            body=body,
            actions=[Action(id="home", label=t.t("menu.continue"))],
            notice=t.t("unstuck.notice", fixed=len(fixed), unfixable=len(unfixable)),
        )
