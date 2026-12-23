"""Tests for the shared, privileged /admin command. [ES] Herramientas administrativas del motor compartido."""

from engine.core import MemoryStore
from engine.service import GameService
from engine.hero import hero_stats, xp_for_level
from engine.professions import xp_for_rank
from conftest import make_hero


def admin_service(content, clock):
    return GameService(content, MemoryStore(), clock, world_seed=12345, admin_accounts={"admin:1"})


def test_admin_command_is_registered_and_help_works_without_a_hero(content, clock):
    service = admin_service(content, clock)

    assert service.commands()["/admin"] == "admin"
    view = service.act("admin:1", "admin")

    assert view.body == [service.texts.t("admin.help")]
    assert "/admin energy" in view.body[0]
    assert "/admin prof" in view.body[0]
    assert service.store.get("hero", "admin:1") is None


def test_non_admin_is_denied_without_changing_hero(content, clock):
    service = admin_service(content, clock)
    make_hero(service, account="player:1")
    before = service.store.get("hero", "player:1")

    view = service.text("player:1", "/admin coins 100")

    assert view.notice == service.texts.t("admin.denied")
    assert service.store.get("hero", "player:1") == before
    view = service.act("player:1", "admin")
    assert view.notice == service.texts.t("admin.denied")
    assert service.store.get("hero", "player:1") == before
    view = service.text("player:1", "/admin prof herreria 20")
    assert view.notice == service.texts.t("admin.denied")
    assert service.store.get("hero", "player:1") == before


def test_admin_sets_profession_rank_for_self_and_learns_non_auto_professions(content, clock):
    service = admin_service(content, clock)
    make_hero(service, account="admin:1")
    rank = 25
    formula = content.balance["professions"]["rank_formula"]

    view = service.text("admin:1", f"/admin prof herreria {rank}")

    hero = service._load("admin:1")
    assert hero.professions["herreria"] == xp_for_rank(formula, rank)
    assert service._prof_rank(hero, "herreria") == rank
    assert "herreria" in hero.learned
    assert view.notice == service.texts.t(
        "admin.prof_set", hero="Lyra", name=service._prof_name("herreria"), rank=rank
    )


def test_admin_sets_profession_rank_by_player_code(content, clock):
    service = admin_service(content, clock)
    make_hero(service, account="player:1", name="Bram")
    code = service.player_code("player:1")
    rank = 50
    formula = content.balance["professions"]["rank_formula"]

    view = service.text("admin:1", f"/admin prof herreria {rank} {code}")

    hero = service._load("player:1")
    assert hero.professions["herreria"] == xp_for_rank(formula, rank)
    assert service._prof_rank(hero, "herreria") == rank
    assert "herreria" in hero.learned
    assert service.store.get("hero", "admin:1") is None
    assert view.notice == service.texts.t(
        "admin.prof_set", hero="Bram", name=service._prof_name("herreria"), rank=rank
    )


def test_admin_explorer_master_title_is_granted_once_and_lowering_keeps_profession_state(content, clock):
    service = admin_service(content, clock)
    make_hero(service, account="admin:1")
    explorer = service._explorer_cfg()
    explorer_pid = explorer["profession"]
    master_rank = int(explorer["ranks"]["master"])
    explorer_title = explorer["title"]
    assert explorer_title == "gran_explorador"

    service.text("admin:1", f"/admin prof {explorer_pid} {master_rank}")
    service.text("admin:1", f"/admin prof {explorer_pid} {master_rank}")
    hero = service._load("admin:1")
    assert hero.titles.count(explorer_title) == 1
    assert explorer_pid not in hero.learned
    assert len([entry for entry in hero.journal if entry.get("k") == "title"
                and entry.get("v", {}).get("t") == explorer_title]) == 1
    service.text("admin:1", f"/admin prof {explorer_pid} 50")
    hero = service._load("admin:1")
    assert service._prof_rank(hero, explorer_pid) == 50
    assert hero.titles.count(explorer_title) == 1

    pid = "herreria"
    held_specs = [spec["id"] for spec in content.professions["specs"][pid][:2]]
    hero.learned.append(pid)
    hero.professions[pid] = xp_for_rank(content.balance["professions"]["rank_formula"], 80)
    hero.prof_titles[pid] = "oficial"
    hero.prof_specs[pid] = held_specs
    hero.spec_xp[held_specs[0]] = 123
    hero.recipe_books.append(f"{pid}:25")
    service._save(hero)

    service.text("admin:1", f"/admin prof {pid} 50")
    lowered = service._load("admin:1")
    assert service._prof_rank(lowered, pid) == 50
    assert lowered.prof_titles[pid] == "oficial"
    assert lowered.prof_specs[pid] == held_specs
    assert lowered.spec_xp[held_specs[0]] == 123
    assert f"{pid}:25" in lowered.recipe_books


def test_admin_rejects_invalid_profession_commands_without_mutation(content, clock):
    service = admin_service(content, clock)
    make_hero(service, account="admin:1")
    before = service.store.get("hero", "admin:1")

    cases = (
        ("/admin prof missing 10", service.texts.t("admin.bad_profession")),
        ("/admin prof comercio 10", service.texts.t("admin.bad_profession")),
        ("/admin prof herreria 0", service.texts.t("admin.range_error", min=1, max=100)),
        ("/admin prof herreria 101", service.texts.t("admin.range_error", min=1, max=100)),
        ("/admin prof herreria nope", service.texts.t("admin.bad_number")),
        ("/admin prof herreria 20 1234", service.texts.t("admin.bad_target")),
        ("/admin prof herreria 20 extra extra", service.texts.t("admin.bad_arguments")),
    )
    for command, expected in cases:
        view = service.text("admin:1", command)
        assert view.notice == expected

    assert service.store.get("hero", "admin:1") == before


def test_admin_profession_reports_missing_hero_without_mutation(content, clock):
    service = admin_service(content, clock)

    view = service.text("admin:1", "/admin prof herreria 20")

    assert view.notice == service.texts.t("admin.no_hero")
    assert service.store.get("hero", "admin:1") is None


def test_admin_grants_item_by_id_and_coins_to_self(content, clock):
    service = admin_service(content, clock)
    make_hero(service, account="admin:1")
    before = service.store.get("hero", "admin:1")

    item_view = service.text("admin:1", "/admin item pocion_vida 2")
    coins_view = service.text("admin:1", "/admin coins 35")

    stored = service.store.get("hero", "admin:1")
    assert stored["backpack"]["pocion_vida"] == before["backpack"]["pocion_vida"] + 2
    assert stored["gold"] == before["gold"] + 35
    assert item_view.notice == service.texts.t(
        "admin.item_granted", item=service._item_label("pocion_vida"), quantity=2, hero="Lyra"
    )
    assert coins_view.notice == service.texts.t("admin.coins_granted", amount=35, hero="Lyra")


def test_admin_targets_player_by_stable_code_even_without_own_hero(content, clock):
    service = admin_service(content, clock)
    make_hero(service, account="player:1", name="Bram")
    code = service.player_code("player:1")

    view = service.text("admin:1", f"/admin@lostrealmsbot coins 40 {code}")

    assert service.store.get("hero", "player:1")["gold"] == 50
    assert service.store.get("hero", "admin:1") is None
    assert view.notice == service.texts.t("admin.coins_granted", amount=40, hero="Bram")


def test_admin_sets_level_and_keeps_xp_points_and_hp_consistent(content, clock):
    service = admin_service(content, clock)
    make_hero(service, account="admin:1")
    hero = service._load("admin:1")
    hero.level = 5
    hero.xp = xp_for_level(content.balance["hero"]["xp_formula"], 5)
    hero.points = 2
    service._save(hero)

    service.text("admin:1", "/admin level 8")
    raised = service._load("admin:1")
    assert raised.level == 8
    assert raised.xp == xp_for_level(content.balance["hero"]["xp_formula"], 8)
    assert raised.points == 0
    assert raised.talents[raised.class_id] == 7
    assert raised.hp == hero_stats(service._kit(raised), 8)["max_hp"]

    raised.hp = 10_000
    service._save(raised)
    service.text("admin:1", "/admin level 3")
    lowered = service._load("admin:1")
    assert lowered.level == 3
    assert lowered.xp == xp_for_level(content.balance["hero"]["xp_formula"], 3)
    assert lowered.points == 0
    assert lowered.talents[lowered.class_id] == 2
    assert lowered.hp == hero_stats(service._kit(lowered), 3)["max_hp"]


def test_admin_sets_energy_max_above_balance_and_clamps_current_energy(content, clock):
    service = admin_service(content, clock)
    make_hero(service, account="admin:1")
    value = int(content.balance["energy"]["max"] * content.balance["invite"]["cap_factor"]) + 37
    hero = service._load("admin:1")
    hero.energy = value + 5
    service._save(hero)

    view = service.text("admin:1", f"/admin energymax {value}")

    stored = service.store.get("hero", "admin:1")
    assert stored["energy_max"] == value
    assert stored["energy"] == value
    assert view.notice == service.texts.t("admin.energy_max_set", value=value, hero="Lyra")


def test_admin_sets_energy_from_zero_to_max_and_resets_regeneration_clock(content, clock):
    service = admin_service(content, clock)
    make_hero(service, account="admin:1")
    hero = service._load("admin:1")
    maximum = service._energy_max(hero)
    hero.energy_at = clock.now() - 100
    service._save(hero)

    zero_view = service.text("admin:1", "/admin energy 0")
    stored = service.store.get("hero", "admin:1")
    assert stored["energy"] == 0
    assert stored["energy_at"] == clock.now()
    assert zero_view.notice == service.texts.t("admin.energy_set", value=0, max=maximum, hero="Lyra")

    max_view = service.text("admin:1", f"/admin energy {maximum}")
    stored = service.store.get("hero", "admin:1")
    assert stored["energy"] == maximum
    assert stored["energy_at"] == clock.now()
    assert max_view.notice == service.texts.t("admin.energy_set", value=maximum, max=maximum, hero="Lyra")


def test_admin_energy_range_uses_target_hero_maximum(content, clock):
    service = admin_service(content, clock)
    make_hero(service, account="admin:1")
    make_hero(service, account="player:1", name="Bram")

    admin = service._load("admin:1")
    admin.energy_max = 5
    service._save(admin)
    target = service._load("player:1")
    target.energy_max = 30
    target.energy_at = clock.now() - 100
    service._save(target)
    code = service.player_code("player:1")

    view = service.text("admin:1", f"/admin energy 30 {code}")

    stored = service.store.get("hero", "player:1")
    assert stored["energy"] == 30
    assert stored["energy_at"] == clock.now()
    assert service.store.get("hero", "admin:1")["energy"] != 30
    assert view.notice == service.texts.t("admin.energy_set", value=30, max=30, hero="Bram")


def test_admin_rejects_bad_items_numbers_targets_and_ranges_without_mutation(content, clock):
    service = admin_service(content, clock)
    make_hero(service, account="admin:1")
    before = service.store.get("hero", "admin:1")
    energy_max = service._energy_max(service._load("admin:1"))

    cases = (
        ("/admin item 61 2", service.texts.t("admin.bad_item")),
        ("/admin item pocion_vida nope", service.texts.t("admin.bad_number")),
        ("/admin coins 0", service.texts.t("admin.range_error", min=1, max="∞")),
        ("/admin level 101", service.texts.t(
            "admin.range_error", min=1, max=content.balance["hero"]["max_level"]
        )),
        ("/admin energymax -1", service.texts.t("admin.range_error", min=1, max="∞")),
        (f"/admin energy {energy_max + 1}", service.texts.t("admin.range_error", min=0, max=energy_max)),
        ("/admin coins 5 1234", service.texts.t("admin.bad_target")),
        ("/admin energymax 20 12345678", service.texts.t("admin.bad_target")),
        ("/admin unknown", service.texts.t("admin.unknown_subcommand")),
        ("/admin item pocion_vida 1 extra extra", service.texts.t("admin.bad_arguments")),
    )
    for command, expected in cases:
        view = service.text("admin:1", command)
        assert view.notice == expected

    assert service.store.get("hero", "admin:1") == before


def test_admin_reports_missing_self_hero_and_rejects_invalid_quantity(content, clock):
    service = admin_service(content, clock)

    missing = service.text("admin:1", "/admin coins 10")
    invalid_quantity = service.text("admin:1", "/admin item pocion_vida 0")

    assert missing.notice == service.texts.t("admin.no_hero")
    assert invalid_quantity.notice == service.texts.t("admin.range_error", min=1, max="∞")
    assert service.store.get("hero", "admin:1") is None
