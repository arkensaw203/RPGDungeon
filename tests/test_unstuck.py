import pytest

from conftest import make_hero
from engine.combat.engine import make_combat
from engine.core import CombatEnded, HeroDowned
from engine.hero import hero_stats


@pytest.mark.parametrize("command", ["/unstuck", "/desatascar"])
def test_unstuck_commands_are_registered_and_work_from_text(service, command):
    make_hero(service)

    assert service.commands()["/unstuck"] == "unstuck"
    assert service.commands()["/desatascar"] == "unstuck"
    assert service.text("test:1", command).kind == "unstuck"


def test_unstuck_bot_mention_and_no_hero_creation_view(service):
    make_hero(service)
    assert service.text("test:1", "/unstuck@lostrealmsbot").kind == "unstuck"

    view = service.text("new:1", "/unstuck")

    assert view.kind.startswith("create")
    assert service.store.get("hero", "new:1") is None


def test_healthy_hero_has_no_repairs(service):
    make_hero(service)

    view = service.act("test:1", "unstuck")

    assert view.kind == "unstuck"
    assert view.notice == service.texts.t("unstuck.notice", fixed=0, unfixable=0)
    assert view.body == [service.texts.t("unstuck.ok")]
    assert [action.id for action in view.actions] == ["home"]


@pytest.mark.parametrize("activity", [
    ["not", "an", "activity"],
    {"kind": "unknown", "until": 123},
    {"kind": "rest"},
    {"kind": "rest", "until": "later"},
    {"kind": "travel", "until": 123},
    {"kind": "travel", "until": 123, "to": [1, "2"]},
])
def test_malformed_activity_is_cleared_before_settle(service, activity):
    make_hero(service)
    stored = service.store.get("hero", "test:1")
    stored["activity"] = activity
    service.store.put("hero", "test:1", stored)

    view = service.act("test:1", "unstuck")

    assert view.kind == "unstuck"
    assert service.store.get("hero", "test:1")["activity"] is None
    assert service.texts.t("unstuck.fix_activity") in "\n".join(view.body)


def test_expired_valid_activity_is_settled_normally(service, clock):
    make_hero(service)
    stored = service.store.get("hero", "test:1")
    stored.update(hp=1, activity={"kind": "rest", "until": clock.now() - 1})
    service.store.put("hero", "test:1", stored)

    view = service.act("test:1", "unstuck")
    hero = service._load("test:1")

    assert hero.activity is None
    assert hero.hp == hero_stats(service._kit(hero), hero.level)["max_hp"]
    assert service.texts.t("inn.rested") in (view.notice or "")


def test_valid_active_timer_is_left_unchanged(service, clock):
    make_hero(service)
    activity = {"kind": "travel", "until": clock.now() + 600, "to": [1, 0]}
    stored = service.store.get("hero", "test:1")
    stored["activity"] = activity
    service.store.put("hero", "test:1", stored)

    view = service.act("test:1", "unstuck")

    assert service.store.get("hero", "test:1")["activity"] == activity
    assert service.texts.t("unstuck.issue_active_activity") in "\n".join(view.body)


def test_finished_combat_is_closed_with_its_outcome(service):
    make_hero(service)
    hero = service._load("test:1")
    enemy_id = "lobo_ceniciento"
    state = make_combat(enemy_id, service.content.enemies[enemy_id], 1, service._kit(hero), seed=42)
    state["outcome"] = "victory"
    service.store.put("combat", hero.id, state)
    xp_before = hero.xp
    kills_before = hero.kills

    view = service.act("test:1", "unstuck")

    assert view.kind == "unstuck"
    assert service.store.get("combat", hero.id) is None
    finished = service._load("test:1")
    assert finished.xp > xp_before
    assert finished.kills == kills_before + 1
    assert service.texts.t("unstuck.fix_combat") in "\n".join(view.body)


@pytest.mark.parametrize("combat", [
    {"outcome": None},
    {"outcome": "victory"},
    {"outcome": "victory", "enemy": {"id": "lobo_ceniciento", "level": 1}, "seed": "bad", "draws": 0,
     "log": [], "hero": {}},
    {"outcome": "victory", "enemy": {"id": "lobo_ceniciento", "level": 1}, "seed": 1, "draws": 0,
     "log": "bad", "hero": {}},
])
def test_unverifiable_combat_is_abandoned_without_consequences(service, combat):
    make_hero(service)
    hero = service._load("test:1")
    service._mark_seen(hero)
    service._save(hero)
    service.store.put("combat", "test:1", combat)
    hero_before = service.store.get("hero", "test:1")
    events = []
    service.bus.subscribe(CombatEnded, events.append)
    service.bus.subscribe(HeroDowned, events.append)

    view = service.act("test:1", "unstuck")

    assert view.kind == "unstuck"
    assert service.store.get("combat", "test:1") is None
    assert service.store.get("hero", "test:1") == hero_before
    assert service.texts.t("unstuck.fix_combat_abandon") in "\n".join(view.body)
    assert events == []


def test_safe_repairs_run_alongside_combat_abandonment(service):
    make_hero(service)
    stored = service.store.get("hero", "test:1")
    stored["activity"] = ["invalid"]
    service.store.put("hero", "test:1", stored)
    service.store.put("combat", "test:1", {"outcome": None})

    view = service.act("test:1", "unstuck")

    assert service.store.get("combat", "test:1") is None
    assert service.store.get("hero", "test:1")["activity"] is None
    body = "\n".join(view.body)
    assert service.texts.t("unstuck.fix_activity") in body
    assert service.texts.t("unstuck.fix_combat_abandon") in body


@pytest.mark.parametrize(
    ("field", "value", "message_key"),
    [
        ("oath", {"fell": "not-a-timestamp"}, "unstuck.issue_oath"),
        ("hp", "not-a-number", "unstuck.issue_vitals"),
    ],
)
def test_unreadable_saved_state_is_reported_without_mutation(service, field, value, message_key):
    make_hero(service)
    stored = service.store.get("hero", "test:1")
    stored[field] = value
    service.store.put("hero", "test:1", stored)
    before = service.store.get("hero", "test:1")

    view = service.act("test:1", "unstuck")

    assert service.store.get("hero", "test:1") == before
    assert service.texts.t(message_key) in "\n".join(view.body)


def test_safe_state_repairs_leave_current_energy_above_legacy_max(service, clock):
    make_hero(service)
    stored = service.store.get("hero", "test:1")
    energy_max = service.content.balance["energy"]["max"]
    belt_item = next(item_id for item_id, item in service.content.items.items() if item.get("belt"))
    stored["energy"] = energy_max + 10
    stored["energy_max"] = energy_max
    stored["energy_version"] = service.content.balance["energy"]["version"]
    stored.update(
        hp=100000,
        downed=True,
        last_regen_at=clock.now() + 100,
        energy_at="broken",
        invites=-2,
        energy_max=0,
        gold=-5,
        bags=-1,
        xp=-3,
        backpack={"item": -2},
        belt={belt_item: -1},
        x="broken",
        y=0,
        home="broken",
        known=[],
        exploration={"1:1": 125, "2:2": -5},
    )
    service.store.put("hero", "test:1", stored)
    for flag in ("oath_confirm", "camp_naming", "dudas_open", "market_open", "corder_open", "feedback_open"):
        service.store.put(flag, "test:1", {"at": clock.now()})

    view = service.act("test:1", "unstuck")
    repaired = service.store.get("hero", "test:1")

    assert repaired["energy"] == energy_max + 10
    assert repaired["energy_max"] == energy_max
    repaired_hero = service._load("test:1")
    assert repaired["hp"] <= hero_stats(service._kit(repaired_hero), repaired_hero.level)["max_hp"]
    assert repaired["downed"] is False
    assert repaired["invites"] == 0
    assert repaired["gold"] == repaired["bags"] == repaired["xp"] == 0
    assert repaired["backpack"]["item"] == repaired["belt"][belt_item] == 0
    assert repaired["x"] == repaired["y"] == 0
    assert "0:0" in repaired["known"]
    assert repaired["exploration"] == {"1:1": 100, "2:2": 0}
    assert repaired["last_regen_at"] == repaired["energy_at"] == clock.now()
    assert all(service.store.get(flag, "test:1") is None for flag in (
        "oath_confirm", "camp_naming", "dudas_open", "market_open", "corder_open", "feedback_open",
    ))
    assert view.kind == "unstuck"


def test_invalid_known_exploration_and_home_types_are_rebuilt(service):
    make_hero(service)
    stored = service.store.get("hero", "test:1")
    stored.update(x="invalid", y=0, home="invalid", known="invalid", exploration=["invalid"])
    service.store.put("hero", "test:1", stored)

    service.act("test:1", "unstuck")
    repaired = service.store.get("hero", "test:1")

    assert (repaired["x"], repaired["y"]) == (0, 0)
    assert "0:0" in repaired["known"]
    assert repaired["exploration"] == {}


def test_invalid_level_is_clamped_and_progression_recalculated(service):
    make_hero(service)
    stored = service.store.get("hero", "test:1")
    stored.update(level=0, xp=999, points=-2)
    service.store.put("hero", "test:1", stored)

    service.act("test:1", "unstuck")
    repaired = service._load("test:1")

    assert repaired.level == 1
    assert repaired.xp == 0
    assert repaired.points == 0


def test_unknown_class_is_reported_without_loading_or_changing_the_record(service):
    make_hero(service)
    stored = service.store.get("hero", "test:1")
    stored["class_id"] = "missing-class"
    service.store.put("hero", "test:1", stored)
    before = service.store.get("hero", "test:1")

    view = service.act("test:1", "unstuck")

    assert service.store.get("hero", "test:1") == before
    assert service.texts.t("unstuck.issue_class") in "\n".join(view.body)


def test_equipment_wear_mismatch_is_report_only(service):
    make_hero(service)
    stored = service.store.get("hero", "test:1")
    stored["gear_wear"] = {"arma": {"id": "different-piece", "cur": 1, "max": 10, "rep": 0}}
    service.store.put("hero", "test:1", stored)
    before = service.store.get("hero", "test:1")

    view = service.act("test:1", "unstuck")

    assert service.store.get("hero", "test:1") == before
    assert service.texts.t("unstuck.issue_equipment") in "\n".join(view.body)
