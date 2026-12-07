from conftest import make_hero
from engine.core import MemoryStore
from engine.service import GameService


def _admin_service(content, clock):
    return GameService(content, MemoryStore(), clock, world_seed=12345, admin_accounts={"test:1"})


def test_new_heroes_store_their_max_and_legacy_heroes_fall_back(service):
    make_hero(service)
    stored = service.store.get("hero", "test:1")
    base_max = service.content.balance["energy"]["max"]
    assert stored["energy_max"] == base_max

    stored.pop("energy_max")
    service.store.put("hero", "test:1", stored)
    hero = service._load("test:1")
    assert hero.energy_max == 0
    assert service._energy_max(hero) == base_max


def test_energy_load_regeneration_and_spending_use_the_hero_max(service, clock):
    make_hero(service)
    hero = service._load("test:1")
    hero.energy_max = 55
    hero.energy = 2
    hero.energy_version = 0
    service._save(hero)

    hero = service._load("test:1")
    assert hero.energy == 55
    assert hero.energy_max == 55

    hero.energy = 54
    hero.energy_at = clock.now() - service._energy_period()
    service._regen_energy(hero, clock.now())
    assert hero.energy == 55

    hero.energy = 54
    hero.energy_at = 123
    assert service._spend_energy(hero, "explore", cost=1)
    assert hero.energy_at == 123

    hero.energy = 55
    service._pay_energy(hero, 1)
    assert hero.energy_at == clock.now()


def test_hero_guide_and_faq_show_the_hero_max(service):
    make_hero(service)
    hero = service._load("test:1")
    hero.energy_max = 65
    hero.energy = 40
    hero.energy_at = service.clock.now()
    service._save(hero)

    assert "40/65" in "\n".join(service.act("test:1", "hero").body)
    assert "40/65" in "\n".join(service.act("test:1", "stats").body)
    assert "40/65" in service._status_line(hero)
    assert "40/65" in "\n".join(service.act("test:1", "oficios").body)
    assert "65" in "\n".join(service.act("test:1", "guide:energy").body)
    assert "65" in "\n".join(service.act("test:1", "duda:d07").body)
    assert service._guide_values(hero)["max_energy"] == 65


def test_each_referral_increases_the_inviter_max_until_the_cap(service):
    make_hero(service, account="test:1")
    base_max = service.content.balance["energy"]["max"]
    service.content.balance["invite"]["bonus_referrer"] = 30
    bonus = service.content.balance["invite"]["bonus_referrer"]

    for account, name in (("test:2", "Bram"), ("test:3", "Mira")):
        make_hero(service, account=account, name=name)
        invited = service._load(account)
        invited.referred_by = "test:1"
        service._pay_referral(invited)

    inviter = service._load("test:1")
    cap = base_max * service.content.balance["invite"]["cap_factor"]
    assert inviter.energy_max == min(cap, base_max + 2 * bonus)
    assert inviter.energy == min(cap, base_max + 2 * bonus)


def test_referral_does_not_reduce_legacy_energy_above_new_max(service):
    make_hero(service, account="test:1")
    base_max = service.content.balance["energy"]["max"]
    stored = service.store.get("hero", "test:1")
    stored["energy"] = base_max + 10
    stored.pop("energy_max")
    service.store.put("hero", "test:1", stored)

    make_hero(service, account="test:2", name="Bram")
    invited = service._load("test:2")
    invited.referred_by = "test:1"
    service._pay_referral(invited)

    inviter = service._load("test:1")
    assert inviter.energy_max == base_max + service.content.balance["invite"]["bonus_referrer"]
    assert inviter.energy == base_max + 10


def test_sync_energy_commands_are_registered(content, clock):
    service = _admin_service(content, clock)

    commands = service.commands()
    assert commands["/sincroenergia"] == "syncenergy"
    assert commands["/syncenergy"] == "syncenergy"


def test_sync_energy_denies_non_admin_without_changing_records(content, clock):
    service = _admin_service(content, clock)
    make_hero(service, account="test:2")
    stored = service.store.get("hero", "test:2")
    stored.update(invites=3, energy=27, energy_max=70)
    service.store.put("hero", "test:2", stored)
    before = service.store.get("hero", "test:2")

    view = service.act("test:2", "syncenergy")

    assert view.notice == service.texts.t("admin.sync_denied")
    assert service.store.get("hero", "test:2") == before


def test_sync_energy_updates_all_heroes_without_changing_current_energy(content, clock):
    service = _admin_service(content, clock)
    for account, name in (("test:1", "Lyra"), ("test:2", "Bram"), ("test:3", "Mira")):
        make_hero(service, account=account, name=name)

    entries = {
        "test:1": {"invites": 0, "energy": 70, "energy_max": 70},
        "test:2": {"invites": 3, "energy": 31, "energy_max": 50},
        "test:3": {"invites": 60, "energy": 44, "energy_max": 50},
    }
    for account, values in entries.items():
        stored = service.store.get("hero", account)
        stored.update(values)
        service.store.put("hero", account, stored)
    energies_before = {
        account: service.store.get("hero", account)["energy"]
        for account in entries
    }

    view = service.act("test:1", "syncenergy")

    assert "3 héroes actualizados" in view.notice
    assert "0 ya estaban al día" in view.notice
    assert service.store.get("hero", "test:1")["energy_max"] == 50
    assert service.store.get("hero", "test:2")["energy_max"] == 53
    assert service.store.get("hero", "test:3")["energy_max"] == 100
    assert {
        account: service.store.get("hero", account)["energy"]
        for account in entries
    } == energies_before

    repeated = service.act("test:1", "syncenergy")
    assert "0 héroes actualizados" in repeated.notice
    assert "3 ya estaban al día" in repeated.notice
    assert {
        account: service.store.get("hero", account)["energy"]
        for account in entries
    } == energies_before


def test_sync_energy_works_during_combat_and_without_an_admin_hero(content, clock):
    service = _admin_service(content, clock)
    make_hero(service, account="test:1")
    make_hero(service, account="test:2", name="Bram")

    stored = service.store.get("hero", "test:2")
    stored["energy_max"] = 70
    service.store.put("hero", "test:2", stored)
    service.store.put("combat", "test:1", {"turn": 1})
    combat_view = service.act("test:1", "syncenergy")
    assert "1 héroes actualizados" in combat_view.notice
    assert service.store.get("hero", "test:2")["energy_max"] == 50

    service.store.delete("hero", "test:1")
    no_hero_view = service.act("test:1", "syncenergy")
    assert no_hero_view.kind.startswith("create")
    assert "0 héroes actualizados" in no_hero_view.notice
