"""Restricted account-management commands for the game service.

[ES]
Para qué sirve: herramientas administrativas para entregar objetos y monedas, ajustar nivel o energía máxima y fijar energía actual.
Documento de diseño: diseno/01-plataforma/arquitectura-modular.md §5
Módulo: capa de servicios; GameService es quien lo integra.
Depende de: la autorización existente, héroes guardados, objetos, balance y textos localizados.
Lo usan: GameService.text() y GameService.act() a través de /admin.
Eventos que publica/escucha: ninguno.
Datos de los que es dueño: ninguno; modifica la ficha del héroe elegido mediante _save().
Reglas que nunca se rompen: solo administradores; objetivos propios o por código estable de jugador; energía actual entre cero y su máximo.
Si cambias esto, revisa: autorización, progresión, inventario, economía, clientes compartidos y pruebas.
Pruebas: tests/test_admin_tools.py.
"""

from __future__ import annotations

import re

from engine.classes import ensure_talents
from engine.hero import Hero, hero_stats, xp_for_level
from engine.messaging.views import View


class AdminMixin:
    """Run privileged game-support operations through the shared engine.

    [ES]
    Qué hace: resuelve /admin con una única autorización para todos los clientes.
    Quién la usa: GameService hereda esta clase.
    Si cambia, afecta: la modificación de fichas de jugadores desde Telegram, web y CLI.
    """

    def _admin_view(self, notice: str | None = None, body: str | None = None) -> View:
        return View(kind="admin", title=self.texts.t("admin.title"), body=[body] if body else [], notice=notice)

    def _admin_command(self, account_id: str, text: str) -> View:
        """Parse and apply /admin commands without going through a player's normal turn."""
        parts = text.strip().split()
        if not self._is_admin(account_id):
            return self._admin_view(notice=self.texts.t("admin.denied"))
        if not parts or parts[0].partition("@")[0].lower() != "/admin":
            return self._admin_view(notice=self.texts.t("admin.bad_arguments"))

        args = parts[1:]
        if not args or args[0].lower() == "help":
            if len(args) > 1:
                return self._admin_view(notice=self.texts.t("admin.bad_arguments"))
            return self._admin_view(body=self.texts.t("admin.help"))

        subcommand = args[0].lower()
        if subcommand not in {"item", "coins", "level", "energymax", "energy"}:
            return self._admin_view(notice=self.texts.t("admin.unknown_subcommand"))

        values = args[1:]
        if subcommand == "item":
            if len(values) not in (2, 3):
                return self._admin_view(notice=self.texts.t("admin.bad_arguments"))
            item_id, raw_value = values[:2]
            target_code = values[2] if len(values) == 3 else None
            if item_id not in self.content.items:
                return self._admin_view(notice=self.texts.t("admin.bad_item"))
        else:
            if len(values) not in (1, 2):
                return self._admin_view(notice=self.texts.t("admin.bad_arguments"))
            raw_value = values[0]
            target_code = values[1] if len(values) == 2 else None

        try:
            value = int(raw_value)
        except ValueError:
            return self._admin_view(notice=self.texts.t("admin.bad_number"))

        if subcommand == "level":
            minimum = 1
            maximum = int(self.content.balance["hero"]["max_level"])
            if not minimum <= value <= maximum:
                return self._admin_view(notice=self.texts.t("admin.range_error", min=minimum, max=maximum))
        elif subcommand != "energy" and value <= 0:
            return self._admin_view(notice=self.texts.t("admin.range_error", min=1, max="∞"))

        if target_code is None:
            target_account = account_id
        else:
            if re.fullmatch(r"\d{8}", target_code) is None:
                return self._admin_view(notice=self.texts.t("admin.bad_target"))
            target_account = self._account_by_code(target_code)
            if target_account is None:
                return self._admin_view(notice=self.texts.t("admin.bad_target"))

        hero = self._load(target_account)
        if hero is None:
            return self._admin_view(notice=self.texts.t("admin.no_hero"))

        if subcommand == "energy":
            maximum = self._energy_max(hero)
            if not 0 <= value <= maximum:
                return self._admin_view(notice=self.texts.t("admin.range_error", min=0, max=maximum))

        if subcommand == "item":
            self._bag_add(hero, item_id, value)
            notice = self.texts.t("admin.item_granted", item=self._item_label(item_id), quantity=value, hero=hero.name)
        elif subcommand == "coins":
            hero.gold += value
            notice = self.texts.t("admin.coins_granted", amount=value, hero=hero.name)
        elif subcommand == "level":
            old_level = hero.level
            hero.level = value
            hero.xp = xp_for_level(self.content.balance["hero"]["xp_formula"], value)
            hero.points = max(0, hero.points + value - old_level)
            ensure_talents(self.content.classes, self.content.balance, hero)
            max_hp = int(hero_stats(self._kit(hero), value)["max_hp"])
            hero.hp = max_hp if value > old_level else min(hero.hp, max_hp)
            notice = self.texts.t("admin.level_set", level=value, hero=hero.name)
        elif subcommand == "energymax":
            hero.energy_max = value
            hero.energy = min(hero.energy, value)
            notice = self.texts.t("admin.energy_max_set", value=value, hero=hero.name)
        else:
            hero.energy = value
            hero.energy_at = self.clock.now()
            notice = self.texts.t("admin.energy_set", value=value, max=self._energy_max(hero), hero=hero.name)

        self._save(hero)
        return self._admin_view(notice=notice)
