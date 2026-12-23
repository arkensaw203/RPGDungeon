"""Guild of a player camp (D-97, provisional): founding, capacity per level, collective counters, castle.

D-269 (0.36): a new camp is born with its guild (tests/test_gremio_desde_el_inicio.py). These tests use camps founded before
it (old_camp_at, no guild): the D-97 rules keep working for them (D-64).

[ES] Pruebas del gremio: lo crea el fundador en su campamento (con nombre único), sus miembros son los del
campamento, el cupo sale del nivel del gremio, los contadores suben al explorar, ganar peleas y recolectar,
sube cuando cumplen, el castillo pide gremio, los campamentos sin gremio siguen igual y ninguna pantalla pasa
de 4 botones. D-327 (0.51): el cupo ya no sale del nivel del gremio sino de la etapa del campamento (10, 15, 25, 40,
50; tests/test_escalera_cupo_oficiales.py) y el castillo pide activos de la semana en lugar de 10 miembros.
"""

from collections import deque

from conftest import make_hero, pass_castle_waves
from engine.combat import make_combat
from engine.core import FixedClock, MemoryStore
from engine.hero import Hero
from engine.service import GameService
from engine.service.game import HUB_BUTTONS, button_cap
from engine.social import guilds as guild_rules
from test_camps import old_camp_at as found_at, place     # D-97: camps founded before D-269 (no guild)

HOUR = 3600


def ids(view):
    return [a.id for a in view.actions]


def set_gold(service, account, gold):
    hero = service._load(account)
    hero.gold = gold
    service._save(hero)


def join(service, account, key="6:0"):
    """Put a hero in a camp straight in the store (the approval flow is tested in test_camps.py)."""
    camp = service.store.get("camp", key)
    camp["members"].append(account)
    service.store.put("camp", key, camp)
    hero = service._load(account)
    hero.camp = key
    service._save(hero)


def set_level(service, level, key="6:0"):
    camp = service.store.get("camp", key)
    camp["level"] = level
    service.store.put("camp", key, camp)


def new_guild(service, account="test:1", name="Lobos Grises"):
    set_gold(service, account, 100)
    ask = service.act(account, "guildnew")
    assert ask.kind == "name_guild" and ask.expects_text, ask.notice
    return service.text(account, name)


def win(service, account, enemy_id="lobo_ceniciento", seed=1):
    hero = service._load(account)
    edef = service.content.enemies[enemy_id]
    state = make_combat(enemy_id, edef, edef["level_min"], service._kit(hero), seed)
    state["outcome"] = "victory"
    service._end_combat(hero, state)
    service._save(hero)


def test_pure_rules():
    levels = [{"capacity": 4, "needs": {"explorations": 10, "victories": 5}},
              {"capacity": 6, "needs": {"explorations": 20}}, {"capacity": 9, "needs": {}}]
    assert [guild_rules.capacity(levels, n) for n in (1, 2, 3, 7)] == [4, 6, 9, 9]   # the last row holds above
    assert guild_rules.needs(levels, 3) == {} and guild_rules.needs(levels, 1) == {"explorations": 10, "victories": 5}
    guild = {"level": 1, "progress": {}}
    assert guild_rules.count(guild, {"explorations": 12, "victories": 0, "gathered": -3})
    assert guild["progress"] == {"explorations": 12}              # only positive amounts count
    assert not guild_rules.can_rise(guild, levels) and not guild_rules.rise(guild, levels)
    guild_rules.count(guild, {"victories": 5})
    assert guild_rules.rise(guild, levels)
    assert guild["level"] == 2 and guild["progress"] == {"explorations": 2, "victories": 0}   # the excess carries over
    guild["level"] = 3
    assert not guild_rules.can_rise(guild, levels)                # top level: nothing more to ask


def test_founder_creates_the_guild_at_the_camp(service):
    make_hero(service, "test:1", "Lyra")
    make_hero(service, "test:2", "Bram")
    found_at(service, "test:1", 6, 0)
    join(service, "test:2")
    place(service, "test:2", 6, 0)
    view = service.act("test:1", "claro")
    assert view.kind == "player_camp" and "campmgmt" in ids(view)        # D-192: 🛡️ Gremio lives in 🏰 Gestionar
    assert ids(service.act("test:1", "campmgmt")) == ["improve", "upgrades", "guild", "gzones", "campinfo", "claro"]   # D-304
    screen = service.act("test:1", "guild")
    # D-291 (0.39): the guild keeps its tools after founding; D-302 (0.39.4): 👥 Miembros, 💰 Fondos and 📢 Chat are buttons
    tools = ["gmembers", "gfunds", "gchat", "garm", "gzones"]
    assert screen.kind == "guild" and ids(screen) == tools + ["guildnew", "rename", "campmgmt"]
    assert not any(line.startswith("/m") for line in screen.body)           # the members live in 👥 Miembros
    assert any(line.startswith("/m1 👑 Lyra") and "🟢 en línea" in line for line in service.act("test:1", "gmembers").body)
    member = service.act("test:2", "guild")                       # a member sees it, but cannot create it
    assert ids(member) == tools + ["leave", "campmgmt"]
    assert "fundador" in service.act("test:2", "guildnew").notice
    place(service, "test:1", 7, 0, backpack={})                    # the founder away from the camp: only looks
    away = service.act("test:1", "guild")
    assert ids(away) == tools + ["home"]                            # 👥 💰 📢 ⚔️ 🔎 from anywhere
    assert service.act("test:1", "guildnew").kind == "guild" and service.store.get("guild", "6:0") is None
    place(service, "test:1", 6, 0)
    set_gold(service, "test:1", 10)                               # the fee: 50 bronze
    assert "monedas" in service.act("test:1", "guildnew").notice
    set_gold(service, "test:1", 100)
    service.act("test:1", "guildnew")
    assert service.text("test:1", "x").kind == "name_guild"       # too short: asked again
    view = service.text("test:1", "Lobos Grises")
    guild = service.store.get("guild", "6:0")
    assert guild["name"] == "Lobos Grises" and guild["level"] == 1 and guild["founder_id"] == "test:1"
    assert view.kind == "guild" and "Lobos Grises" in view.notice and "guildnew" not in ids(view)
    assert service._load("test:1").gold == 100 - service.content.balance["guild"]["found_coins"]
    news = [v for acc, v in service.tick() if acc == "test:2"]
    assert news and news[0].kind == "guild_news" and "Lobos Grises" in news[0].body[0]
    camp_view = service.act("test:2", "campinfo")                  # D-302: ℹ️ Información (from 🏰 Gestionar)
    assert any("Lobos Grises" in line for line in camp_view.body)  # the camp's info names its guild
    assert service.act("test:1", "guildnew").kind == "guild"      # one guild per camp
    assert service.store.get("guild", "6:0")["name"] == "Lobos Grises"


def test_cancel_and_moving_away_found_nothing(service):
    make_hero(service, "test:1", "Lyra")
    found_at(service, "test:1", 6, 0)
    set_gold(service, "test:1", 100)
    service.act("test:1", "guildnew")
    assert service.act("test:1", "guild").kind == "guild"          # ❌ Cancelar goes back to the guild screen
    service.text("test:1", "Lobos Grises")                         # a later text founds nothing
    assert service.store.get("guild", "6:0") is None
    assert service._load("test:1").gold == 100


def test_guild_names_are_unique(service):
    make_hero(service, "test:1", "Lyra")
    make_hero(service, "test:2", "Bram")
    found_at(service, "test:1", 6, 0)
    found_at(service, "test:2", -6, 0)
    new_guild(service, "test:1", "Lobos Grises")
    set_gold(service, "test:2", 100)
    service.act("test:2", "guildnew")
    view = service.text("test:2", "lobos grises")                  # same name without case: taken
    assert view.kind == "name_guild" and service.store.get("guild", "-6:0") is None
    assert service.text("test:2", "Campo 1 6").kind == "guild"     # a camp's name is fine for a guild
    assert service.store.get("guild", "-6:0")["name"] == "Campo 1 6"


def test_the_cap_is_the_stage_s_and_the_guild_level_no_longer_adds(service):
    # [ES] D-327 (0.51): antes el cupo seguía al nivel del gremio (D-97); ahora es el de la etapa del campamento (D-253.1)
    make_hero(service, "test:1", "Lyra")
    found_at(service, "test:1", 6, 0)
    camp = service.store.get("camp", "6:0")
    assert service._members_cap(camp) == 10                        # the campamento stage, without a guild
    new_guild(service)
    assert service._members_cap(camp) == 10                        # creating the guild changes nothing
    service.tick()                                                 # the first tick keeps the old cap (5) as the floor
    for n, name in ((2, "Bram"), (3, "Cora"), (4, "Dara"), (5, "Eric")):
        make_hero(service, f"test:{n}", name)
        join(service, f"test:{n}")
    camp = service.store.get("camp", "6:0")
    camp["members"] += [f"ghost:{n}" for n in range(5)]            # 10 of 10
    service.store.put("camp", "6:0", camp)
    make_hero(service, "test:6", "Fina")
    place(service, "test:6", 6, 0)
    view = service.act("test:6", "askjoin")                        # full until the next stage
    assert "lleno" in view.notice and "etapa siguiente" in view.notice
    assert "test:6" not in service.store.get("camp", "6:0").get("requests", [])
    guild = service.store.get("guild", "6:0")
    guild["level"] = 4                                             # the guild's level no longer adds room
    service.store.put("guild", "6:0", guild)
    assert service._members_cap(camp) == 10
    set_level(service, 3)                                          # the aldea stage: room for 15
    assert service._members_cap(service.store.get("camp", "6:0")) == 15
    service.act("test:6", "askjoin")
    asks = [v for acc, v in service.tick() if acc == "test:1" and v.kind == "camp_join"]
    service.act("test:1", asks[0].actions[0].id)
    assert "test:6" in service.store.get("camp", "6:0")["members"]
    assert any("11 de 15" in line for line in service.act("test:1", "campinfo").body)   # D-302: in ℹ️ Información


def test_creating_a_guild_never_kicks_anyone(service):
    make_hero(service, "test:1", "Lyra")
    found_at(service, "test:1", 6, 0)
    set_level(service, 4)                                          # D-327: the aldea stage, 15 (the old count gave 8)
    for n in range(2, 7):
        make_hero(service, f"test:{n}", f"Miembro{chr(64 + n)}")
        join(service, f"test:{n}")
    new_guild(service)                                             # guild level 1 gave 5: the cap stays 15
    camp = service.store.get("camp", "6:0")
    assert len(camp["members"]) == 6 and service._members_cap(camp) == 15
    assert all(service._load(f"test:{n}").camp == "6:0" for n in range(2, 7))
    camp["members"] += [f"ghost:{n}" for n in range(9)]            # 15 of 15
    service.store.put("camp", "6:0", camp)
    make_hero(service, "test:9", "Zora")
    place(service, "test:9", 6, 0)
    assert "lleno" in service.act("test:9", "askjoin").notice     # 15 of 15


def test_counters_rise_with_exploring_winning_and_gathering(service, clock):
    make_hero(service, "test:1", "Lyra")
    make_hero(service, "test:2", "Bram")
    found_at(service, "test:1", 6, 0)
    record = service._upgrades("6:0")
    record["fund"] = {"madera": 15, "piedra": 10, "fibra": 5}
    service.store.put("upgrades", "6:0", record)
    service.act("test:1", "claim:7:0")                             # territory: no fights while we count
    new_guild(service)
    place(service, "test:1", 7, 0, backpack={}, energy=50)
    service.act("test:1", "do:explore:3")
    clock.advance(3 * service.content.balance["explore"]["minutes"] * 60 + 5)
    service.view("test:1")
    done = service.store.get("guild", "6:0")["progress"]["explorations"]
    assert 1 <= done <= 3 and done == 50 - service._load("test:1").energy    # 1 exploration per energy spent
    place(service, "test:1", 7, 0, backpack={})                    # drop the finds: count only what is gathered
    service.act("test:1", "do:gather:2")
    clock.advance(2 * service.content.balance["gather"]["minutes"] * 60 + 5)
    service.view("test:1")
    gathered = sum(service._load("test:1").backpack.values())
    progress = service.store.get("guild", "6:0")["progress"]
    assert gathered > 0 and progress["gathered"] == gathered
    win(service, "test:1")
    win(service, "test:1", seed=2)
    assert service.store.get("guild", "6:0")["progress"]["victories"] == 2
    win(service, "test:2")                                         # not a member: counts for nobody
    assert service.store.get("guild", "6:0")["progress"]["victories"] == 2
    join(service, "test:2")
    win(service, "test:2")
    assert service.store.get("guild", "6:0")["progress"]["victories"] == 3
    place(service, "test:2", 6, 0)
    service.act("test:2", "leave")                                 # leaving the camp = leaving the guild
    win(service, "test:2")
    assert service.store.get("guild", "6:0")["progress"]["victories"] == 3


def test_the_guild_rises_when_the_members_meet_its_needs(service):
    make_hero(service, "test:1", "Lyra")
    make_hero(service, "test:2", "Bram")
    found_at(service, "test:1", 6, 0)
    join(service, "test:2")
    place(service, "test:2", 6, 0)
    new_guild(service)
    service.tick()
    levels = service.content.balance["guild"]["levels"]
    need = levels[0]["needs"]
    view = service.act("test:2", "guild")
    assert "guildup" not in ids(view)
    assert any(f"0/{need['explorations']}" in line for line in view.body)
    assert "no cumplen" in service.act("test:2", "guildup").notice
    guild = service.store.get("guild", "6:0")
    guild["progress"] = {k: n for k, n in need.items()}
    guild["progress"]["explorations"] += 5
    service.store.put("guild", "6:0", guild)
    place(service, "test:1", 7, 0)                                 # away from the camp: told to go back
    away = service.act("test:1", "guild")
    assert "guildup" not in ids(away) and any("Vuelve al campamento" in line for line in away.body)
    view = service.act("test:2", "guild")                          # any member at the camp can do it
    assert "guildup" in ids(view) and len(view.actions) <= HUB_BUTTONS     # D-291: the guild screen is a hub (8)
    view = service.act("test:2", "guildup")
    guild = service.store.get("guild", "6:0")
    assert guild["level"] == 2 and guild["progress"]["explorations"] == 5 and guild["progress"]["victories"] == 0
    assert "subió a nivel 2" in view.notice and "caben" not in view.notice      # D-327: the level no longer gives room
    news = [v for acc, v in service.tick() if acc == "test:1"]
    assert news and news[0].kind == "guild_news"


def test_no_castle_without_a_guild_that_is_ready(service):
    # [ES] D-304 (0.41): el gremio listo es una línea de ⏫ Siguiente nivel (antes lo pedía ⬆️ Agrandar)
    make_hero(service, "test:1", "Lyra")
    found_at(service, "test:1", 6, 0)
    cfg = service.content.balance["guild"]
    service.content.balance["ladder"]["castle_active"] = cfg["castle_min_members"]   # D-327: 10 active, not 40, here
    castle = next(s["from_level"] for s in service.content.balance["camps"]["stages"] if s["id"] == "castillo")
    set_level(service, castle - 1)
    camp = service.store.get("camp", "6:0")
    camp["trial_won"] = True                                       # the Noche de prueba is its own gate (D-99, test_raids.py)
    service.store.put("camp", "6:0", camp)
    pass_castle_waves(service, "6:0")                              # and the 🌊 growing waves (D-329, their own tests)
    need = service.content.balance["upgrades"]["castle_min_built"]     # D-101: the castle also asks 15 improvements
    built = {uid: 0 for uid in list(service._upgrade_catalog())[:need] + ["torres_arqueros", "foso"]}   # D-304: and its 2 works
    service.store.put("upgrades", "6:0", {"built": built, "works": {}, "tech": {}})
    place(service, "test:1", 6, 0, backpack={"madera": 999, "piedra": 999, "fibra": 999}, chests=99)   # 🪎 chests from level 6 (D-92)
    view = service.act("test:1", "lvlgive")                        # the materials go in, but the guild is not ready
    assert view.kind == "camp_lvlup" and "lvlgo" not in ids(view) and "guild" in ids(view) and len(view.actions) <= 4
    assert "🏰 Para pasar a castillo hace falta:" in view.body and any(line.startswith("▫️") for line in view.body)
    assert service.store.get("camp", "6:0")["level"] == castle - 1
    new_guild(service)
    guild = service.store.get("guild", "6:0")
    guild["level"] = cfg["castle_min_level"]
    service.store.put("guild", "6:0", guild)
    for n in range(2, cfg["castle_min_members"]):                  # one active member short
        make_hero(service, f"test:{n}", f"Miembro{chr(64 + n)}")
        join(service, f"test:{n}")
        service.act(f"test:{n}", "home")                           # D-327: they played this week
    service.store.put("pantry", "6:0", {"rations": 99.0, "at": service.clock.now()})   # food for the 10 who play
    assert "lvlgo" not in ids(service.act("test:1", "lvlup"))
    assert service.act("test:1", "lvlgo").notice == "Todavía falta algo de la lista."
    assert service.store.get("camp", "6:0")["level"] == castle - 1
    make_hero(service, "test:99", "Ultimo")
    join(service, "test:99")
    service.act("test:99", "home")
    camp = service.store.get("camp", "6:0")
    assert len(camp["members"]) == cfg["castle_min_members"] and all(ok for _, ok in service._castle_needs(camp))
    view = service.act("test:1", "lvlup")
    assert ids(view) == ["lvlgo", "improve"]
    service.act("test:1", "lvlgo")
    assert service.store.get("camp", "6:0")["level"] == castle
    assert service._castle_needs(service.store.get("camp", "6:0")) == []   # a castle asks nothing more


def test_camps_without_a_guild_behave_as_before(service):
    make_hero(service, "test:1", "Lyra")
    found_at(service, "test:1", 6, 0)
    for level, cap in ((1, 10), (3, 15), (7, 40)):                 # D-327: the stage's cap, as with a guild
        set_level(service, level)
        camp = service.store.get("camp", "6:0")
        assert service._members_cap(camp) == cap
        assert service._castle_needs(camp) == []
    set_level(service, 1)
    view = service.act("test:1", "lvlup")                          # D-304: ⏫ Siguiente nivel
    assert not any("castillo" in line for line in view.body)       # going up below the castle asks nothing of the guild
    record = service._upgrades("6:0")
    record["built"].update({"fogon": 0.0, "empalizada": 0.0})
    service.store.put("upgrades", "6:0", record)
    service.act("test:1", "lvlgive")
    assert service.store.get("camp", "6:0")["level"] == 2
    set_level(service, 9)                                          # an old castle keeps growing its territory without a guild
    record = service._upgrades("6:0")
    record["fund"] = {"madera": 15, "piedra": 10, "fibra": 5}
    service.store.put("upgrades", "6:0", record)
    service.act("test:1", "claim:6:1")
    camp = service.store.get("camp", "6:0")
    assert camp["level"] == 9 and [6, 1] in camp["zones"]
    make_hero(service, "test:2", "Bram")
    win(service, "test:1")                                         # no guild: nothing is counted anywhere
    assert list(service.store.items("guild")) == []


def test_member_lines_show_when_each_one_last_played(service, clock):
    make_hero(service, "test:1", "Lyra")
    make_hero(service, "test:2", "Bram")
    found_at(service, "test:1", 6, 0)
    join(service, "test:2")
    service.act("test:2", "hero")                                  # Bram presses a button now
    clock.advance(2 * HOUR)
    view = service.act("test:1", "gmembers")                       # D-302: the members live in 👥 Miembros
    # D-291 (0.39): the same member lines as the guild had before founding: code, 👑, online or when they last played
    lines = [line for line in view.body if line.startswith("/m")]
    assert lines[0].startswith("/m1 👑 Lyra") and "🟢 en línea" in lines[0]
    assert "Bram" in lines[1] and "⚪ activo hace 2 h" in lines[1]
    clock.advance(3 * 24 * HOUR)
    assert any("Bram" in line and "hace 3 días" in line for line in service.act("test:1", "gmembers").body)


def test_gremio_command_and_no_camp(service):
    # [ES] D-269 (0.36): sin campamento, /gremio abre el gremio desde el primer momento (crear o buscar uno)
    make_hero(service, "test:1", "Lyra")
    assert service.commands()["/gremio"] == "guild"
    view = service.act("test:1", "guild")
    assert view.kind == "gremio_none" and ids(view)[:2] == ["gnew", "glist"]
    assert service.act("test:1", "guildup").kind == "gremio_none"
    view = service.act("test:1", "guildnew")                         # 🛡️ Crear gremio: the guild from the first moment...
    assert view.kind == "gremio_none" and "🥉20" in view.notice          # ...costs 🥉20 (a new hero has 🥉10)


def test_every_guild_screen_keeps_four_buttons(content):
    """Crawl every button from the camp screen, as founder and as member, with and without a guild."""

    def build(role, with_guild, path):
        service = GameService(content, MemoryStore(), FixedClock(), world_seed=7)
        make_hero(service, "test:1", "Lyra")
        make_hero(service, "test:2", "Bram")
        found_at(service, "test:1", 6, 0)
        set_level(service, 3)                                      # the pantry button too: 4 on the camp screen
        join(service, "test:2")
        place(service, "test:2", 6, 0)
        if with_guild:
            new_guild(service)
            guild = service.store.get("guild", "6:0")
            guild["progress"] = dict(service.content.balance["guild"]["levels"][0]["needs"])
            service.store.put("guild", "6:0", guild)
        account = "test:1" if role == "founder" else "test:2"
        view = service.act(account, "claro")
        for action in path:
            view = service.act(account, action)
        return service, view

    for role in ("founder", "member"):
        for with_guild in (False, True):
            seen, queue = set(), deque([[]])
            while queue:
                path = queue.popleft()
                service, view = build(role, with_guild, path)
                if view.layout:                 # D-189/D-244: rows of their own (📍 Zona, D-288 screens): a wide last row
                    assert view.layout[-1] == 1 and sum(view.layout) == len(view.actions), (path, view.layout)
                    assert len(view.actions) <= max(HUB_BUTTONS, button_cap(view.kind)), (role, with_guild, path, view.kind, ids(view))
                else:
                    assert len(view.actions) <= button_cap(view.kind), (role, with_guild, path, view.kind, ids(view))   # D-297
                assert not service.texts.missing, (path, service.texts.missing)
                key = (view.kind, tuple(ids(view)))
                if key in seen or len(path) >= 3:
                    continue
                seen.add(key)
                for action_id in ids(view):
                    if not action_id.startswith(("claim:", "go:", "goto:")):
                        queue.append(path + [action_id])
            assert any(kind == "guild" for kind, _ in seen), (role, with_guild)


def test_old_heroes_and_camps_load(service):
    """Camps and heroes saved before the guild existed keep working (no new field is required)."""
    make_hero(service, "test:1", "Lyra")
    service.store.put("camp", "0:3", {"name": "Viejo", "founder": "Lyra", "founder_id": "test:1",
                                       "members": ["test:1"], "relations": {}, "asked": [], "x": 0, "y": 3})
    hero = Hero.from_dict(service.store.get("hero", "test:1"))
    hero.camp, hero.x, hero.y = "0:3", 0, 3
    service.store.put("hero", "test:1", hero.to_dict())
    view = service.act("test:1", "claro")
    assert view.kind == "player_camp" and "guild" in ids(service.act("test:1", "campmgmt"))   # D-192: in 🏰 Gestionar
    assert service.act("test:1", "guild").kind == "guild"
