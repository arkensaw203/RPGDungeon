# Tunable numbers. Every change here goes to the balance log with its reason.
# [ES] Números de balance ajustables. Cada cambio se anota en el registro de balance con su motivo.
# Lo usan: engine/combat, engine/world, engine/service, engine/social (guild, D-97).

combat:
  stamina_max: 5          # [ES] Aguante máximo (fichas)
  crit_chance: 0.10
  crit_mult: 1.5
  damage_spread: [0.9, 1.1]
  partial_block: 0.3      # [ES] bloquear un golpe no bloqueable frena solo esto
  dodge_basic: 0.5        # [ES] 🌀 Esquivar básico: la mitad del daño
  flee_base: 0.55
  flee_per_initiative: 0.03
  flee_min: 0.2
  flee_max: 0.9
  toxicity_max: 100

chain:                       # [ES] 0.31 (D-225 a D-232): el combate en cadena de las 6 clases nuevas (diseno/04-combate/combate-en-cadena.md). Firme: la cadena, los costos y los combos; borrador: los porcentajes
  energy:
    start: 5                 # [ES] la pelea arranca con 5 de energía
    per_turn: 2              # [ES] +2 al empezar cada turno, antes de pagar (un gastador de 6 se paga con 4 en la mano). Sin tope de energía (D-226)
    basic_gain: 1            # [ES] el Básico cuesta 0 y da +1 extra
    defend_cost: 1           # [ES] 🛡️ Defenderse es la acción del turno y cuesta 1 de energía
    item_cost: 1             # [ES] tomar una poción (o una venda) también es la acción del turno y cuesta 1
  costs: {B: 0, H1: 2, H2: 3, H3: 6}   # [ES] Básico, Constructor, Preparador y Gastador (firme)
  role_of: {defensa: tanque, curacion: sanador, ataque: dps, soporte: soporte}   # [ES] rol de la especialización → rol de la cadena
  orders:                    # [ES] el orden de cada rol, gastador incluido (firme; pendiente 6: el del tanque, defensa antes que agro, está en revisión: se cambia aquí)
    tanque: [B, H2, H1, H3]
    sanador: [B, H1, H2, H3]
    dps: [H1, H2, H3]        # [ES] el Básico va libre (nunca corta ninguna cadena)
    soporte: [H2, H1, H3]
  mark_bonus:                # [ES] premio del gastador por marcas (borrador; pendiente 1 del parche): 2 marcas +10 %, 3-4 +25 %, 5 o más +50 %
    - {marks: 2, bonus: 0.10}
    - {marks: 3, bonus: 0.25}
    - {marks: 5, bonus: 0.50}
  no_combo_mult: 0.85        # [ES] gastador sin combo (sin el orden del rol o con menos de 3 botones distintos): pega al 85 % (el parche dice 80-90 %)
  combo_min_distinct: 3      # [ES] un combo válido exige al menos 3 botones distintos (contando el gastador)
  variety:                   # [ES] bono por variedad: combos distintos cobrados (D-229). Pendiente 5 del parche: si dura la pelea ("fight") o para siempre ("permanent")
    scope: fight
    steps:
      - {combos: 2, bonus: 0.02}
      - {combos: 3, bonus: 0.03}
  target_cap: 5              # [ES] ninguna habilidad en área o a varios jugadores toca a más de 5 a la vez, en ninguna clase (firme)
  guard_cap: 0.75            # [ES] el aguante o la esquiva del tanque nunca frena más del 75 % de un golpe (aunque el premio lo suba)
  extend_cap: 3              # [ES] Disparo arcano y Lentitud alargan un turno la marca o la fragilidad activa, pero nunca a más de 3 turnos por delante
  second_role_level: 5       # [ES] D-230: al nivel 5 aprendes tu segundo rol (la otra especialización de tu clase), gratis
  keep_points: true          # [ES] D-238.4 (dueño, 11-oct-2026): cada rol guarda los suyos. Antes false; pendiente 4 del parche: false = al cambiar de rol se recogen y se reparten de nuevo los puntos; true = cada rol guarda los suyos
  hybrid:                    # [ES] D-231: al nivel 10, 🔀 modo híbrido (mezclar habilidades de tus dos roles). En el juego desde la 0.54 (D-312, D-330): engine/classes/talents.py (toggle_hybrid, chain_bar), pantalla 🔀 Modo híbrido en 🎛️ Barra de combate
    level: 10                # [ES] nivel desde el que se abre (además hace falta el segundo rol, chain.second_role_level). Bajarlo lo abre antes a todos; subirlo lo cierra a quien quede debajo (su elección queda guardada y vuelve al llegar)
    max_mixed: 3             # [ES] D-312 (dueño, 20-oct-2026, E-210): los 3 botones de rol (Constructor, Preparador, Gastador) se pueden cambiar por los del mismo puesto del otro rol; siguen 4 botones (el Básico no cambia). Antes null (no se ofrecía); D-238.3 decía 1. 0 o null = no se ofrece
  no_threat: []              # [ES] pendiente 2 del parche: ids de habilidades de DPS que no generan agro (el agro solo cuenta en grupo, que todavía no existe)

travel:
  first_minutes: 1           # [ES] D-197 (confirmada): 1 minuto real por cuadro (10 cuadros = 10 minutos). Antes (D-78) 2 minutos las 2 primeras zonas
  steps_per_minute: 0        # [ES] D-197: 0 = cada zona tarda lo mismo, lejos o cerca. Con un número N, cada N zonas más lejos del Claro o de tu campamento sumaría 1 minuto (D-78 usaba 2: 2, 2, 3, 3, 4...)
  max_minutes: 20            # [ES] tope por zona si steps_per_minute vuelve a sumar minutos (con 0 no influye)
  walk_max: 50               # [ES] D-244 (0.33, confirmada): pasos que se pueden sumar en 🔗 Moverte ("hasta 50 sin problema")
  level_per_lejania: 0.9     # [ES] nivel de la zona = 1 + Lejanía × esto

energy:                      # [ES] energía para toda acción fuera del combate (D-65, D-78)
  max: 50
  per_day: 72                # [ES] se recupera de a 1, repartido en el día (1 cada 36 min)
  per_move: 0                # [ES] D-190 (confirmada): moverse entre zonas no gasta energía, solo tiempo (antes 1 por zona, D-78). Subirlo vuelve a cobrar cada zona del viaje
  per_explore: 1             # [ES] cada exploración
  per_gather: 1              # [ES] cada recolección
  batch: [1, 5, 10, 20, 40]  # [ES] D-87: cuánta energía gastar seguido al explorar o recolectar (más "todo"); moverse no va en lote. D-351 (0.63.1): el 1, de a una vuelta
  version: 2                 # [ES] subirlo llena la energía de todos una vez (0.6.1: todos a 50). Nunca toca el progreso

invite:                      # [ES] invitar jugadores da energía (D-65): se paga apenas el invitado entra con el enlace y crea su héroe
  bonus_referrer: 1
  bonus_invited: 0
  reward_level: 1
  cap_factor: 2              # [ES] la energía extra puede llegar hasta 2 × el máximo

community:                   # [ES] D-350 (0.63.1): el chat global de jugadores (enlace comprobado por el dueño el 1-nov-2026)
  # [ES] Sale al pie de 👤 Héroe en los tres clientes (engine/service/game.py _hero_view). Vacío ("") = no se muestra.
  # Es un enlace público para jugadores: nunca poner aquí el chat de informes ni nada del servidor (D-345).
  global_chat_url: "https://t.me/+ljZ8QIYYDQFhYTM1"

talents:                     # [ES] talentos por nivel (D-68, D-79): 1 punto por nivel en una especialización de tu clase
  # [ES] Puntos en una especialización para desbloquear sus 8 habilidades (D-79). Con todo en una sola,
  # la 4.ª llega al nivel 11, la 5.ª al 17, la 6.ª al 25, la 7.ª al 35 y la 8.ª al 47 (de 100 niveles).
  unlock: [1, 3, 6, 10, 16, 24, 34, 46]
  passive_cap: 50            # [ES] cuántos puntos por especialización cuentan para la mejora pasiva (tope +50 %)
  respec_cost_per_level: 10  # [ES] reiniciar la especialización cuesta 10 💰 por nivel (D-74)
  passive:                   # [ES] mejora por punto, según el rol (D-79: ~1 % por punto; antes 3 %, era demasiado)
    ataque: {attack: 0.01}               # [ES] +1 % de ataque por punto
    defensa: {hp: 0.0125, armor: 0.002}  # [ES] D-110: +1,25 % de vida por punto (antes 1 %) y +0,2 puntos de armadura por punto (nuevo) (+10 con 50 puntos, sin pasar gear.armor_cap). La defensa aguanta más a medida que sube; al nivel 6 (el Guardián) suma solo +1
    curacion: {hp: 0.0085, attack: 0.004} # [ES] repartido: +0,85 % de vida (D-110, antes 0,6 %) y +0,4 % de ataque: la curación es la que más vida deja al terminar
    soporte: {attack: 0.005, hp: 0.006}  # [ES] repartido: +0,5 % de ataque y +0,6 % de vida (D-110, antes 0,6 % y 0,4 %): el soporte queda entre el ataque y la defensa, también en la vida que le queda
  dual: {min_points: 10, cost_bags: 3}   # [ES] D-88: doble especialización: 10 puntos en tu especialización principal y 3 💰 bolsas

explore:
  minutes: 5
  encounter: 0.45
  item: 0.35                 # [ES] el resto es oro
  xp_per_step: 3             # [ES] pedido del dueño: explorar da experiencia en cada vuelta
  xp_full_zone: 15           # [ES] y un extra al dejar una zona explorada al 100 %
  around_radius: 1           # [ES] D-107: con tu zona al 100 %, explorar sigue con las casillas de alrededor (1 = las 8 vecinas) sin moverte
  arrival_encounter_scale: 0.25   # [ES] D-266 (0.34, confirmada): pelea al llegar a cada zona del viaje = peligro del terreno × esto. Con 0,25: de 6 a 14 % (antes 1,0: de 25 a 55 %, "vas a morir muchas veces"). El campamento y la fogata protegen (0 %)

wild_level:                  # [ES] D-266 (0.34, confirmada): los monstruos de afuera (moverte, explorar, recolectar y 🏹 Cazar) salen de TU nivel, de `below` menos a `above` más; antes salían del nivel de la zona (sube con la distancia al inicio). Las mazmorras, los campamentos enemigos y las incursiones siguen con su regla. El nivel de la zona sigue para los recursos y la experiencia de recolectar
  below: 1
  above: 2

explorer:                    # [ES] D-112 (confirmada): el oficio 🧭 Explorador (sube explorando) y lo que ve de más en el mapa según su rango (mapa-infinito-y-viaje.md §1.14). Su beneficio (+5 de exploración por vuelta al rango 100) está en content/professions.yaml. Números propuestos por Claude: se ajustan en la beta
  profession: explorador     # [ES] id del oficio en content/professions.yaml (estable: los héroes guardan su experiencia con este id)
  xp_per_step: 5             # [ES] experiencia de Explorador por cada vuelta de exploración...
  xp_full_zone: 6            # [ES] ...y un extra al dejar una zona al 100 %. Unos 6 por ⚡ en total, como refinar (6): rango 25 en ~3 semanas, 50 en ~3 meses, 100 en ~1 año dedicado (la curva es la de todos los oficios)
  ranks:                     # [ES] desde qué rango de Explorador se abre cada cosa (⚒️ Oficios muestra la lista)
    travel: 10               # [ES] ⏱️ 📒 Lugares lista hasta places_listed lugares importantes con su tiempo y su código /irN (D-223)
    recon: 10                # [ES] D-172: 🔭 Reconocer de lejos (/reconocer) las ❓ mazmorras y los 👹 campamentos hasta recon.range.recon zonas (1: las 8 vecinas)
    camps_near: 25           # [ES] 👹 ve los campamentos enemigos hasta near_radius zonas, aunque no los haya pisado
    infiltrate: 30           # [ES] 🕵️ Infiltrarse en un campamento enemigo
    recon_far: 30            # [ES] D-172: 🔭 Reconocer hasta recon.range.recon_far zonas (2)
    camps_all: 50            # [ES] 👹 ve los campamentos enemigos de todo su mapa (13 × 13, map_view.radius)
    recon_wide: 50           # [ES] D-172: 🔭 Reconocer hasta recon.range.recon_wide zonas (3)
    strength: 75             # [ES] 👹 ve desde el mapa la fuerza de cada campamento: cuántos enemigos quedan, de qué nivel y su jefe
    master: 100              # [ES] 🏅 título Gran Explorador
  base_sight: 1              # [ES] cualquiera ve los campamentos de su zona y de las 8 vecinas
  near_radius: 3             # [ES] desde el rango camps_near: hasta 3 zonas a la redonda (7 × 7)
  places_listed: 8           # [ES] desde el rango travel, 📒 Lugares lista hasta 8 lugares con su tiempo (sin ese rango, 3; los botones siguen siendo 3). D-301: el tope es por tipo (Mazmorras, Campamentos...); las 🔥 fogatas salen siempre todas
  map_lines: 4               # [ES] cuántos campamentos enemigos lista el mapa debajo de los cuadritos (los más cercanos). D-223 (0.30.2): sin uso, el mapa no lista nada; queda hasta E-207
  title: gran_explorador     # [ES] id del título del rango 100 (estable; se guarda en Hero.titles)
  stealth_max: 0.5           # [ES] D-172: 🥷 Sigilo nunca pasa de 50 % (el oficio da hasta 25 % al rango 100, perk stealth de content/professions.yaml, y la 🎓 🕵️ Infiltrado hasta 10 puntos más: 35 %)

recon:                       # [ES] D-172 (confirmada; números propuestos por Claude, se ajustan en la beta): 🔭 Reconocer de lejos con el 🧭 Explorador (mapa-infinito-y-viaje.md §1.14). Ves lo que hay en una ❓ mazmorra o un 👹 campamento enemigo sin ir: lo mismo que vería cualquiera que llegue ese día
  energy: 2                  # [ES] cada reconocimiento cuesta 2 ⚡ (no es una pelea, no te mueve y se puede hacer en medio de un lote). Uno por lugar y día
  range: {recon: 1, recon_far: 2, recon_wide: 3}   # [ES] hasta cuántas zonas a la redonda llega según el umbral de explorer.ranks que alcanzaste (10 → 1, 30 → 2, 50 → 3). Nunca tu propia zona: eso es 🕵️ Infiltrarse o entrar
  explorer_xp: 12            # [ES] experiencia de Explorador por reconocimiento: 6 por ⚡, como explorar (explorer.xp_per_step + xp_full_zone)
  hero_xp: 6                 # [ES] experiencia de héroe: la de 2 vueltas de explorar (explore.xp_per_step × 2), para que el ⚡ no rinda menos que explorando
  coins_per_level: 2         # [ES] premio en monedas: nivel del lugar × 2 🥉 (nivel 4: 8 🥉; nivel 40: 80 🥉), parecido a lo que dan 2 ⚡ de explorar en monedas. Sin objeto que se vende (P-120 sigue abierta)
  listed: 6                  # [ES] cuántos lugares lista la pantalla 🔭 (los más cercanos); botones: los 3 primeros sin reconocer hoy + ↩️ Volver

map_scroll:                  # [ES] D-311 parte 5 (confirmada, E-180) y D-326 (0.50, cómo se aplicó; provisional): el 🗺️ pergamino de mapa del 🧭 Explorador (engine/service/map_scroll.py; mapa-infinito-y-viaje.md §1.9.4). Quien lo usa ve a color, para siempre, las zonas que el Explorador investigó al 50 % en una región; solo el color (ni recursos, ni nodos, ni lugares). Números propuestos por Claude (E-250): se ajustan en la beta
  item: pergamino_mapa       # [ES] id del objeto en content/items.yaml (estable: va en la mochila, en las órdenes del 🏛️ Mercado y en 📦 Entregas)
  rank: 15                   # [ES] rango de 🧭 Explorador desde el que se hacen (entre el 10 de ⏱️ y 🔭 y el 25 de 👹 a 3 zonas). Antes, el botón 🗺️ Pergaminos ni aparece (D-287), salvo que lleves alguno
  region: 6                  # [ES] la región es un cuadrado de 6 × 6 zonas de una cuadrícula fija; la del Claro va de (-3, -3) a (2, 2) y cada 🔥 fogata (cada 12 zonas) cae cerca del centro de la suya. Cambiarlo cambia las regiones de los pergaminos NUEVOS (los hechos guardan su centro, su tamaño y sus zonas)
  min_zones: 6               # [ES] zonas investigadas por ti al 50 % o más (map_view.fog.color_at) que tiene que tener la región; las 🔥 fogatas no cuentan (se ven siempre)
  energy: 5                  # [ES] ⚡ por pergamino (como 5 vueltas de explorar)
  materials: {piel: 1}       # [ES] un pergamino es piel: 1 🦌 piel (sale de cazar bestias). Lo que se gasta de la mochila
  explorer_xp: 30            # [ES] experiencia de 🧭 Explorador por pergamino: 6 por ⚡, como explorar y 🔭 Reconocer
  price_min: 1               # [ES] el precio es libre (D-311: "al precio que quiera"): en el 🏛️ Mercado su banda va de 1 🥉...
  price_max: 10000           # [ES] ...a 1 🥇 (10 000 🥉), en lugar de 0,25 a 10 veces la referencia (market.price_min/max, D-26). Excepción de la banda (D-326, E-251)

enemy_camps:                # [ES] D-112 (confirmada): 👹 campamentos enemigos que cambian de lugar cada día (mapa-infinito-y-viaje.md §1.14). Números propuestos por Claude: se ajustan en la beta
  density: 0.03              # [ES] cada día, ~3 % de las zonas de Lejanía 2 o más tienen uno (en un mapa de 13 × 13, unos 4 o 5). Nunca en el Claro, la guarida ni el territorio de un campamento de jugadores, ni dos días seguidos en la misma zona. Cambiarlo mueve los campamentos del día
  min_lejania: 2             # [ES] desde qué Lejanía pueden salir
  garrison: [4, 8]           # [ES] cuántos enemigos tiene cada uno, contando al jefe (el último)
  level_bonus: 1             # [ES] la guarnición es del nivel de la zona + 1 (§6.2 de supervivencia: nunca más de + 2)
  chief_hp_mult: 1.8         # [ES] el jefe es el más fuerte del bioma, con 80 % más de vida...
  chief_attack_mult: 1.2     # [ES] ...y 20 % más de ataque: una versión élite, solo en esa pelea (la Noche de prueba usa 2,0 y 1,3, pensada para varios)
  fight_energy: 2            # [ES] cada pelea del asalto cuesta 2 ⚡, como una presa (D-108): ~22 de experiencia por ⚡ con el nivel + 1, y el cofre una vez por campamento. Nunca es automática (D-114)
  chest:                     # [ES] el cofre del que termina al jefe
    coins_per_level: 25      # [ES] monedas = nivel del campamento × 25 🥉 (nivel 4: 1 🥈; unas 15 peleas comunes)
    materials: [3, 5]        # [ES] unidades de los materiales que tiene la zona (según su peso)
    gear_chance: 0.5         # [ES] probabilidad de una pieza de equipo del nivel del campamento (el sorteo de botín de siempre, nunca equipo de artesano; las peleas comunes dan 15 %, y 10 % desde el nivel 10)
    xp: 60                   # [ES] experiencia del cofre, × (1 + 0,15 × (nivel − 1)) como matar (D-108)
  share:                     # [ES] lo que gana cada uno que peleó ahí ese día (ganó o perdió; huir no cuenta) cuando el campamento cae, menos el que lo termina (se lleva el cofre)
    coins_per_level: 8       # [ES] nivel × 8 🥉
    xp: 30                   # [ES] × (1 + 0,15 × (nivel − 1)): como una pelea más
  infiltrate:                # [ES] 🕵️ Infiltrarse (Explorador de rango explorer.ranks.infiltrate o más): no es una pelea
    energy: 3                # [ES] cuesta 3 ⚡
    detect_base: 0.45        # [ES] probabilidad de que te descubran en el rango 30...
    detect_per_rank: 0.005   # [ES] ...menos 0,5 puntos por cada rango más (rango 100: 10 %)...
    detect_min: 0.05         # [ES] ...y nunca menos de 5 %. Si te descubren, peleas con un guardia (a mano)
    explore_points: 10       # [ES] si sale bien, +10 % de exploración de esa zona (la única forma de explorarla mientras el campamento siga en pie)...
    explorer_xp: 15          # [ES] ...y 15 de experiencia de Explorador (5 por ⚡, como explorar). Una vez por campamento y día

dungeons:                    # [ES] D-164, D-170, D-171 (confirmadas): mazmorras para uno (mazmorras-y-bandas.md §0). Lugar fijo (semilla del mundo); lo de adentro cambia cada día: la familia que la llena (content/dungeons.yaml), su jefe, el camino y el botín. Números propuestos por Claude: se ajustan en la beta
  stretch: 6                 # [ES] el mapa se parte en tramos de 6 × 6 zonas; cada tramo tiene 2 o 3 entradas (D-181, D-182; en un mapa de 13 × 13, unas 10 a 12). Cambiarlo MUEVE las entradas (no borra nada: lo guardado es por héroe y por día)
  second_chance: 1.0         # [ES] D-181: todo tramo tiene una 2.ª entrada (antes 0.5: 1 o 2). Subirla solo agrega entradas: las que había no se mueven
  third_chance: 0.5          # [ES] D-181: probabilidad de una 3.ª entrada en el tramo ("2 o 3 por zona", entendido por tramo: E-126)
  min_lejania: 2             # [ES] desde qué Lejanía hay entradas (nunca en el Claro). Tampoco en la guarida ni en el territorio de un campamento de jugadores; un campamento enemigo en pie tapa la entrada ese día
  spacing: 1                 # [ES] dos entradas del mismo tramo nunca quedan pegadas (a 1 zona o menos)
  deep_share: 0.25           # [ES] 1 de cada 4 entradas es 🌀 profunda; las demás, 🕳️ chicas
  hint_radius: 2             # [ES] D-171: el héroe sabe que hay una entrada (🔭 la lista; D-223: el 🗺️ Mapa ya no la dibuja) si pisaste o estudiaste una zona a 2 o menos de ella; qué es (🕳️ o 🌀) lo sabes al pisar su zona o estudiarla desde la de al lado (explorar alrededor, D-107)
  level_bonus: 1             # [ES] la mazmorra es del nivel de su zona + 1, como los campamentos enemigos
  coin_unit: 4               # [ES] lo que suelta en monedas una pelea común de nivel 1, en promedio (4 🥉); sube 10 % por nivel como en el combate (coin_level_scale). Los cofres se cuentan en "peleas de monedas"
  coin_level_scale: 0.1      # [ES] el mismo 10 % por nivel que usa el combate para las monedas de cada victoria
  map_lines: 3               # [ES] cuántas entradas lista el 🗺️ Mapa debajo de los cuadritos (las más cercanas). D-223 (0.30.2): sin uso, el mapa no lista nada; queda hasta E-207
  small:                     # [ES] 🕳️ mazmorra chica (como los delves de Elder Scrolls Online): estructura fija, recompensa modesta
    rooms: 4                 # [ES] 4 salas y el jefe: 5 peleas, siempre las mismas cantidades (D-164)
    fight_energy: 2          # [ES] cada pelea cuesta 2 ⚡, como una presa o un asalto (D-108): 10 ⚡ toda la mazmorra. Nunca es automática (D-114)
    boss_hp_mult: 1.8        # [ES] el jefe: el más fuerte de la familia de hoy en ese nivel, con 80 % más de vida...
    boss_attack_mult: 1.2    # [ES] ...y 20 % más de ataque (como el jefe de un campamento enemigo)
    chest:                   # [ES] el cofre del jefe, una vez por mazmorra y día. Sin experiencia extra: la experiencia es la de las peleas (D-118)
      coin_fights: 1.5       # [ES] monedas de 1,5 peleas comunes de su nivel (nivel 4: 8 🥉; nivel 40: 29 🥉)
      materials: [1, 3]      # [ES] de 1 a 3 materiales de la familia de hoy (content/dungeons.yaml; D-165: también de otros oficios)
      gear_chance: 0.2       # [ES] 20 % de una pieza de equipo de su nivel de CUALQUIER clase y tipo (D-165: para vender a quien la use); nunca equipo de artesano
  deep:                      # [ES] 🌀 mazmorra profunda (como el Deep Dungeon de Final Fantasy XIV): pisos hacia abajo hasta donde aguantes. Son pisos de la mazmorra, no del mundo (D-58 sigue)
    enter_energy: 2          # [ES] entrar (una bajada nueva) cuesta 2 ⚡ además de la primera pelea
    fight_energy: 2          # [ES] cada pelea cuesta 2 ⚡, como en la chica
    two_fights_chance: 0.35  # [ES] desde el piso 2, cada piso tiene 1 pelea o, con esta probabilidad, 2 (sale del día: igual para todos)
    level_per_floor: 1       # [ES] cada piso más abajo, los enemigos suben 1 nivel...
    hp_per_floor: 0.05       # [ES] ...y tienen 5 % más de vida...
    attack_per_floor: 0.03   # [ES] ...y 3 % más de ataque por piso (piso 10: nivel + 9, +45 % de vida, +27 % de ataque)
    boss_every: 5            # [ES] cada 5 pisos, la última pelea es el jefe de la familia de hoy
    boss_hp_mult: 1.8        # [ES] el jefe de piso, encima de lo del piso: +80 % de vida...
    boss_attack_mult: 1.2    # [ES] ...y +20 % de ataque
    pot:                     # [ES] la bolsa de la bajada: se llena piso a piso y se cobra al salir
      coin_fights: 0.5       # [ES] cada piso despejado suma monedas de media pelea común de su nivel
      materials: 1           # [ES] y 1 material de la familia de hoy
      gear_chance: 0.3       # [ES] cada piso de jefe: 30 % de una pieza de cualquier clase y tipo (D-165)
    defeat_keep: 0.5         # [ES] si caes o huyes en una pelea, la bajada termina y te quedas con la mitad de la bolsa (lo que ganaste en cada pelea es tuyo igual). 🚪 Salir con lo ganado entre pelea y pelea se la lleva entera
    top_listed: 3            # [ES] cuántos muestra la lista 🏆 del día de cada mazmorra profunda

presence:                    # [ES] D-96 (provisional): ver a los otros jugadores de tu zona en 📍 Zona y cruzártelos al explorar o recolectar. Solo información: sin premio, sin pelea (mapa-infinito-y-viaje.md §1.13)
  minutes: 15                # [ES] un jugador "está" en la zona si tocó un botón en los últimos 15 min (o si su héroe explora, recolecta o duerme ahí, aunque tenga el chat cerrado)
  max_listed: 5              # [ES] cuántos nombres muestra 📍 Zona como mucho; el resto sale como "… y N más" (pantallas cortas, D-86)
  cross_chance: 0.15         # [ES] probabilidad, en cada vuelta de exploración o recolección sin pelea, de cruzarte con alguien que esté en tu zona (a cada uno, una vez por lote)
  bonfire_seconds: 60        # [ES] D-265/D-274 (0.36): 👥 Jugadores de la fogata lista a los que tocaron un botón ahí en el último minuto (60 segundos). El contador "N/20" usa la regla de 15 min de arriba (minutes)

bonfire:                     # [ES] D-265 y D-277 (confirmadas, 0.37): las 9 hogueras, el tope de 20 y el reparto de los que llegan
  cap: 20                    # [ES] tope de jugadores por fogata (D-265): "👥 N/20 en la fogata" (N con la regla de 15 min de presence.minutes). Llena, los jugadores nuevos nacen en la siguiente con lugar y quien viaja a ella sigue hasta la más cercana con lugar; a nadie que ya está se lo mueve
  spacing: 12                # [ES] D-224, D-265: una hoguera cada 12 zonas (el Claro en (0, 0) y las demás en múltiplos de 12). Cambiarlo MUEVE las hogueras y el peligro de todo el mapa (la Lejanía se cuenta desde la más cercana, D-277)
  ring: 1                    # [ES] anillos de hogueras alrededor del Claro: 1 = las 8 de alrededor (9 en total, D-265). 0 = solo el Claro, como antes de la 0.37

regen:
  hp_full_minutes: 30         # [ES] D-284 (0.38, pedido del dueño): fuera de combate la vida vuelve sola, de 0 a llena en 30 minutos (antes 240, 4 horas). Las pociones siguen siendo más rápidas
  downed_full_minutes: 30     # [ES] D-284 (0.38, el dueño): también 30 minutos si caíste (antes 500, unas 8 horas, D-83): caer no cuesta tiempo extra

hero:
  start_gold: 10
  belt_slots: {pocion_vida: 3, venda: 2, pocion_mayor: 1, unguento: 2, botiquin: 1, vendaje_maestro: 1}     # [ES] cuánto cabe en el cinturón de cada cosa (D-109: 1 🍷 poción mayor, la hace la Alquimia; D-111: ungüentos, botiquín y vendaje de la Medicina)
  start_belt: {pocion_vida: 2, venda: 1}
  start_backpack: {pocion_vida: 2, venda: 2}
  backpack_capacity: 60      # [ES] RETIRADO desde la 0.62 (D-338): ya no lo lee el motor; la mochila cuenta tipos (bloque backpack de abajo).
                             # [ES] Era D-87: 60 de espacio, cada unidad ocupaba 1. La clave queda como historia (no se borra).
  backpack:                  # [ES] D-338 (confirmada por el dueño el 23-oct-2026: "quiero poder farmear mucho más, aunque tarde, y que el límite sea el inventario") y D-339 (cómo se aplicó; provisional). engine/service/backpack.py
    types: 50                # [ES] D-338: hasta 50 TIPOS de artículo distintos (recursos, pociones y remedios, comida, muebles, pergaminos, mochilas de oficio sin poner…); el equipo va aparte
    per_type: 30             # [ES] D-338: hasta 30 unidades de cada tipo (30 × 50 = 1.500 como mucho). Una 🎒 mochila de oficio puesta lo sube a 40 o 50 para los recursos de su oficio (prof_backpacks)
    gear_pieces: 20          # [ES] D-338/D-339: las piezas de equipo SUELTAS en la mochila van aparte, con su propio tope (cada pieza es única: durabilidad, firma, encantamiento; no se apilan). El 20 lo eligió Claude (provisional, E-288). Lo puesto y el cinturón nunca cuentan
    prof_slots: 3            # [ES] D-338: hasta 3 mochilas de oficio puestas a la vez, de oficios distintos
                             # [ES] D-338.4 y D-90: lo que ya tienes nunca se pierde: quien pasa un tope lo conserva todo y solo no puede sumar más de ese tipo (o tipos nuevos) hasta bajar. El botín, los hallazgos y los premios entran aunque pasen el tope
  defeat_gold_loss: 0.1
  # [ES] Experiencia total para llegar al nivel N = base × (N − 1) ^ exponent (D-78). Con toda la energía
  # cada día, el nivel 100 llega en unos 2,5 años; quien juega menos tarda más. Nivel 10 en ~18 días, 20 en ~70.
  xp_formula: {base: 120, exponent: 2.35}
  xp_level_scale: 0.15       # [ES] D-108: la experiencia de matar y de recolectar sube 15 % por cada nivel de la zona o del enemigo (el mismo número que tenía el combate)
  max_level: 100             # [ES] D-78: 100 niveles por ahora

prof_backpacks:              # [ES] D-338 (confirmada el 23-oct-2026) y D-339 (cómo se aplicó; provisional): las 🎒 mochilas de oficio (engine/service/backpack.py; inventario-y-mochilas.md §0). Se LLEVAN (no son una ranura de equipo): hasta hero.backpack.prof_slots (3), de oficios distintos, desde 🎒 Mochila → 🎒 Mochilas de oficio. Puesta, los recursos de su oficio (gathers, skins y rare de content/professions.yaml) van a su compartimento: no ocupan los tipos generales (D-339, E-287) y caben hasta su per_type de cada uno. Las recetas (rango 5 y 40) están en content/professions.yaml
  items:                     # [ES] id del objeto (content/items.yaml, kind prof_bag) -> su oficio y el tope por tipo de los recursos de ese oficio. IDs estables: solo se agregan (retired: true para retirar una)
    mochila_lenador: {profession: lenador, per_type: 40}               # [ES] D-338: la básica, desde un rango bajo (5): 40 por tipo
    mochila_lenador_grande: {profession: lenador, per_type: 50}        # [ES] D-338: la del rango 40: 50 por tipo
    mochila_minero: {profession: minero, per_type: 40}
    mochila_minero_grande: {profession: minero, per_type: 50}
    mochila_herbolario: {profession: herbolario, per_type: 40}
    mochila_herbolario_grande: {profession: herbolario, per_type: 50}
    mochila_pescador: {profession: pescador, per_type: 40}
    mochila_pescador_grande: {profession: pescador, per_type: 50}
    mochila_desollador: {profession: desollador, per_type: 40}         # [ES] la carne y la piel son botín (entran siempre, D-90): esta mochila sirve sobre todo para que no ocupen tipos
    mochila_desollador_grande: {profession: desollador, per_type: 50}

world:
  epoch: 2                   # [ES] NO TOCAR sin permiso explícito del dueño (D-64): subir este número BORRA el progreso de todos los jugadores. El reinicio a la época 2 fue el único autorizado

world_clock:                 # [ES] D-126 (confirmada: "día, tarde y noche en el mundo; cada franja del día da recursos distintos, y un día del mundo dura hasta 4 días reales"), D-239.9 (confirmada: 4 días reales) y D-334 (0.58, cómo se aplicó; Claude, provisional). El reloj del mundo, igual para todos (engine/world/world_clock.py; mundo-vivo-y-viaje.md §2). No guarda nada: sale de la hora
  day_hours: 96              # [ES] D-239.9: un día del mundo dura 96 horas reales (4 días); cada franja, un tercio: 32 horas. Como 32 no es múltiplo de 24, quien juega siempre a la misma hora ve las tres en 4 días (P-86). Se multiplica por time_scale (la consola --fast lo acelera)
  anchor: 1792472400         # [ES] el instante (segundos UTC) en que empezó un ☀️ día del mundo: el 20-oct-2026 a las 05:00 UTC (medianoche en UTC−5). NO CAMBIAR: movería la franja de todos al instante. Con este valor, el reloj fijo de las pruebas (1.000.000) cae al empezar una 🌇 tarde
  bands: [dia, tarde, noche] # [ES] ids estables de las franjas, en orden (textos world_clock.* en content/locales/es_dia_y_hora.yaml); cada una dura day_hours ÷ 3
  min_weight: 0.5            # [ES] ningún recurso pesa menos de esto en una franja (ninguno desaparece)...
  max_weight: 2.0            # [ES] ...ni más de esto
  weights:                   # [ES] D-334: cuánto pesa cada recurso en el sorteo de cada vuelta de 🧺 Recolectar (y en los hallazgos de 🔎 Explorar) según la franja; lo que no está vale 1,0. Cambia la MEZCLA de la vuelta, no cuántas unidades da: 🪓 Talar y 🎣 Pescar (un solo recurso) rinden igual. Números de Claude (E-276): se ajustan en la beta
    dia: {madera: 1.25, piedra: 1.25, fibra: 1.2, arcilla: 1.15, pieza_metal: 1.1, lino: 1.2, mazorca: 1.2, miel: 1.2, bayas: 1.15, datiles: 1.15, sal: 1.15}   # [ES] ☀️ de día: madera, piedra y lo que crece al sol
    tarde: {}                # [ES] 🌇 la tarde: lo de siempre (la mezcla de antes de la 0.58)
    noche: {hierba_curativa: 1.3, setas: 1.3, musgo: 1.3, raiz_amarga: 1.25, nenufar: 1.25, flor_escarcha: 1.25, resina: 1.15, pescado: 1.3}   # [ES] 🌙 de noche: hierbas, setas, musgo y pescado

time_zones:                  # [ES] D-124 (confirmada: "cada jugador elige su zona horaria para ver las horas, pero los horarios de combate y de eventos son los mismos para todos") y D-334 (0.58, cómo se aplicó; provisional): ⚙️ Opciones → 🕐 Zona horaria (engine/core/timezones.py, engine/service/world_time.py). Solo cambia cómo se VEN las horas; ninguna regla la lee
  default: utc               # [ES] la zona de quien nunca eligió: UTC, la que el juego ya usaba (el 📔 Diario y el corte del día iban en UTC). Cambiarla cambia lo que ven todos los que no eligieron (E-275)
  offsets: [-12, 14]         # [ES] con ➖ 1 h / ➕ 1 h se llega a cualquier hora fija de UTC−12 a UTC+14 (ids "utc-5", "utc", "utc+1")
  per_page: 6                # [ES] zonas por página en la pantalla 🕐 Zona horaria (con ➡️ y ↩️ quedan 8 botones, el tope de un centro, D-192)
  presets:                   # [ES] los botones de un toque. Ids ESTABLES (se guardan en "prefs"): solo se agregan; para sacar uno, retired: true (quien ya lo eligió conserva su hora). tz = zona IANA (con horario de verano si el servidor la conoce: el paquete tzdata de requirements.txt); offset = sus horas fijas si no. Nombres: tz.preset.<id> en es_dia_y_hora.yaml
    - {id: mx, tz: America/Mexico_City, offset: -6}    # [ES] México y Centroamérica (UTC−6, sin horario de verano desde 2022)
    - {id: co, tz: America/Bogota, offset: -5}         # [ES] Colombia, Perú, Ecuador y Panamá (UTC−5)
    - {id: ve, tz: America/Caracas, offset: -4}        # [ES] Venezuela, Bolivia y el Caribe (UTC−4)
    - {id: cl, tz: America/Santiago, offset: -4}       # [ES] Chile (UTC−4; UTC−3 en su verano)
    - {id: ar, tz: America/Argentina/Buenos_Aires, offset: -3}   # [ES] Argentina, Uruguay y Paraguay (UTC−3)
    - {id: es, tz: Europe/Madrid, offset: 1}           # [ES] España (UTC+1; UTC+2 en verano)
    - {id: us, tz: America/New_York, offset: -5}       # [ES] EE. UU., costa este (UTC−5; UTC−4 en verano)

terrain:                     # [ES] D-186 (confirmada): el terreno del mapa es "como jugando Tetris": piezas de 4 zonas de distintas formas y colores, encajadas (engine/world/mapgen.py terrain_at, bloques de 4 × 4). Cambiar esto CAMBIA el terreno (enemigos y peligro) de zonas ya visitadas; los recursos no se mueven (D-185)
  climate_slope: 0.02        # [ES] cuánto se enfría cada zona hacia el norte (y positiva) y se calienta hacia el sur
  climate_strength: 3.0      # [ES] cuánto pesa el clima: los terrenos "cold" salen hasta 3 veces más al norte, los "hot" al sur

class_change:                # [ES] D-270 (0.35, confirmada): 🔄 Cambiar de clase (🌟 Talentos o /cambiarclase). Se conservan nivel, oficios, monedas y equipo; los puntos de nivel se reparten solos en el rol nuevo
  prices: [0, 100, 1000, 3000, 5000]   # [ES] 🥉 de cada cambio: el 1.º gratis, después 🥈1, 🥈10, 🥈30 y 🥈50; el último se repite para siempre (el dueño: "primer cambio 1, el siguiente 10, el siguiente 30 y luego 50 para siempre")

permadeath:                  # [ES] D-147 (confirmada, E-31: "muerte permanente opcional; se activa en ⚙️ Opciones con doble confirmación; una sola muerte: el héroe queda en la historia y hay que crear uno nuevo; premios solo de prestigio") y D-336 (0.60, cómo se aplicó; provisional; números de Claude). engine/service/permadeath.py
  max_level: 10              # [ES] se jura solo hasta este nivel del héroe (E-281: hasta el 10 / siempre / solo al crear). 0 = en cualquier nivel
  confirm_minutes: 10        # [ES] las dos confirmaciones valen 10 minutos: un botón viejo no la activa solo
  hall_shown: 10             # [ES] cuántos caídos muestra el 🪦 Salón de los caídos (/caidos), del último al primero
  titles:                    # [ES] premios solo de prestigio: títulos por días vividos con 💀 (ids estables: nombres en story.titles.<id>, es/en_muerte_permanente.yaml). No dan estadísticas ni monedas
    - {id: hierro_7, days: 7}
    - {id: hierro_30, days: 30}
    - {id: hierro_100, days: 100}

places:                      # [ES] D-267 (0.34): 📒 Lugares
  camps_listed: 5            # [ES] cuántos campamentos de jugadores (los más cercanos) entran en 📒 Lugares aunque nunca los hayas pisado ("los jugadores van a poder ver los lugares donde alguien empezó a construir un campamento")

map_view:                    # [ES] el mapa de 🧭 Explorar → 🗺️ Mapa (pedido del dueño: tan ancho como el mensaje e igual de alto)
  radius: 6                  # [ES] 6 → 13 × 13 cuadritos; más de 6 puede partir las filas en teléfonos chicos (375 puntos)
  mates_listed: 8            # [ES] D-286 (0.38.1): cuántos compañeros del gremio nombra el mapa arriba de la cuadrícula (después "…y N más"; Claude)
  fog:                       # [ES] D-212 y D-220 (0.30): el mapa vuelve a los puntos grises. Cada zona se ve gris hasta que la investigas al color_at %; el punto crece por etapas para que se vea que vas avanzando. Solo el 🔥 Claro se ve siempre
    color_at: 50             # [ES] desde este % la zona muestra el color de su terreno y su tipo entra en la leyenda (dueño: "cuando lo investigas al 50 %")
    stages:                  # [ES] de menos a más (at = desde qué %); el nombre de cada una está en content/locales (map.fog.name.<id>). notice: avisa al llegar
      - {id: unknown, at: 0, mark: "▫️"}               # [ES] sin investigar
      - {id: traces, at: 1, mark: "◽", retired: true}   # [ES] D-223 (0.30.2): retirada; el mapa queda en blanco ▫️ hasta el color                 # [ES] con rastros: ya sabes el primer recurso (exploration.reveal_at)
      - {id: scouted, at: 25, mark: "◻️", notice: true, retired: true}   # [ES] D-223: retirada (el dueño: "pasa de blanco al color de la zona")

resources:                   # [ES] D-87: regiones de recursos del mapa (cambiar escalas o umbrales mueve los recursos de un mundo ya creado)
  per_page: 8                # [ES] cuántos recursos muestra cada página de 📦 Recursos en la mochila
  region_scale: {madera: 5, piedra: 4, fibra: 3, hierba_curativa: 3, pieza_metal: 6, arcilla: 4}   # [ES] tamaño base de las manchas de cada recurso
  biome_bonus: 0.25          # [ES] cuánto ayuda el bioma (más madera en el bosque)
  threshold: 0.62            # [ES] desde qué fuerza un recurso aparece en la zona
  max_per_zone: 3            # [ES] una zona tiene de 1 a 3 recursos de base (los 6 de siempre: no cambian con D-180)
  fixed:                     # [ES] zonas con recursos fijos (no suman recursos del terreno ni nodos)
    "0:0": {madera: 1.0, fibra: 0.8}
  terrain:                   # [ES] D-180, D-183 (provisional; números propuestos por Claude): encima de los de base, cada zona suma recursos propios de su terreno (content/biomes.yaml "own"; catálogo de 10 a 15 por terreno). Sorteo propio: nunca mueve los de base
    add: [2, 3]              # [ES] cada zona suma 2 o 3 de los propios de su terreno...
    total: [4, 6]            # [ES] ...sin quedar con menos de 4 ni pasar de 6 recursos de tierra en total (con 1 de base suma 3; el agua va aparte)
    richness: [0.3, 1.0]     # [ES] riqueza de cada propio (cuánto sale al recolectar, como la de los de base)
    foreign_chance: 0.3      # [ES] D-185 (confirmada: "bastante aleatorio"; el número lo propuso Claude): cada recurso propio de la zona tiene 3 de 10 de salir del catálogo de OTRO terreno (árboles donde no deberían, sal en el bosque...)
  wood:                      # [ES] D-300 (0.40) y D-303 (0.41.1, orden del dueño, 20-oct-2026: "los bosques deberían tener, las montañas deberían tener, o sea, en todos lugares, en menor medida, pero deberían tener"; números de Claude, provisionales): la 🪵 madera está en TODA zona que no es fija ni hoguera (engine/world/resources.py wood_resource). Solo suma: ninguna zona pierde un recurso y puede pasar del tope de 3. Sin este bloque, el reparto de antes de D-300
    resource: madera         # [ES] el recurso que se suma
    forest: [bosque, bosque_oscuro, selva]   # [ES] en las zonas cuyo terreno VISIBLE es uno de estos, la madera va PRIMERA (se conoce desde la primera exploración, 1 %)...
    forest_min: 1.0          # [ES] ...y vale 1,0, la más rica de la zona (D-303; D-300 tenía 0,7). Cuánto sale al recolectar, como la riqueza de los de base
    elsewhere_max: 0.5       # [ES] D-303: en los demás terrenos (montaña, pradera, desierto...), si la madera no era de base, se suma pobre: de 0,3 a 0,5 según su fuerza en la zona, justo después de los de base. Si ya era de base, queda como estaba
    threshold: 0.62          # [ES] sin uso desde la 0.41.1 (D-303: la madera ya está en todas las zonas). En D-300 decía desde qué fuerza se sumaba fuera del bosque

exploration:                 # [ES] D-87: cada zona se explora por porcentaje
  per_step: [15, 30]         # [ES] cada exploración suma entre 15 % y 30 %
  reveal_at: [1, 20, 40, 60, 80, 100]   # [ES] con estos % se conoce el 1.º, 2.º, 3.º... recurso de la zona (D-183: hasta 6 de tierra; antes [1, 50, 100] para 3, y nadie conoce menos que antes); al 100 % se ve todo, también el 🐟 pescado (D-179: el mapa pinta el terreno, no el recurso). D-303 (0.41.1): la 🪵 madera sumada (resources.wood) no ocupa uno de estos lugares: en el bosque va primera y se conoce al 1 % junto con el 1.º de siempre; en el resto, justo después de los de base, junto con el recurso que tocaba (nadie conoce menos que antes)

stock:                       # [ES] D-87: los recursos de cada zona se agotan si se recolecta mucho, y vuelven con el tiempo
  per_unit: 0.02             # [ES] cada unidad recolectada baja el recurso un 2 % (50 unidades lo vacían)
  regen_per_hour: 0.02       # [ES] y vuelve un 2 % por hora (de vacío a lleno: unas 50 horas)
  regen_mult:                # [ES] D-305 (0.42, confirmada por el dueño el 20-oct-2026, E-227): los 6 recursos de base vuelven 3 por hora en cada zona en vez de 1 (6 % por hora; de vacío a lleno, unas 17 horas). Los propios del terreno y el 🐟 pescado no están aquí: siguen ×1 (2 % por hora). Se multiplica con el ⛲ Pozo. Antes (D-300, 0.40) solo la 🪵 madera, ×2
    madera: 3.0              # [ES] D-305: ×3 (era 2,0 por D-300)
    piedra: 3.0              # [ES] D-305: ×3 (era 1)
    fibra: 3.0               # [ES] D-305: ×3 (era 1)
    hierba_curativa: 3.0     # [ES] D-305: ×3 (era 1)
    pieza_metal: 3.0         # [ES] D-305: ×3 (era 1)
    arcilla: 3.0             # [ES] D-305: ×3 (era 1)
  min_yield: 0.15            # [ES] por debajo de esto, el recurso está agotado y no da nada
  tend:                      # [ES] D-145 (confirmada, E-29: "los oficios aceleran y aumentan esa regeneración") y D-336 (0.60, cómo se aplicó; provisional; números de Claude): quien recolecta con el oficio de ese recurso aprendido (🪓 Leñador, ⛏️ Minero, 🌿 Herbolario, 🎣 Pescador) cuida la zona: ese recurso vuelve más rápido ahí un tiempo. Lo explica 📋 Mis oficios → 🌱 Recursos que vuelven (D-340, 0.62.1; hasta la 0.62 salía en 📍 Zona: "🌱 … vuelve más rápido por …"). Solo `_stock` (game.py); la 🌾 cosecha de la muralla no lo cuenta
    per_rank: 0.02           # [ES] +2 % de lo que vuelve por cada rango del oficio (rango 10: +20 %; rango 50: el doble)...
    max_bonus: 1.0           # [ES] ...sin pasar de +100 % (vuelve al doble como mucho)
    hours: 24                # [ES] cuánto dura desde la última vuelta que recolectó (cada vuelta lo renueva; uno más fuerte reemplaza al más débil, uno más débil no acorta al más fuerte)
    min_rank: 1              # [ES] desde qué rango cuenta (1 = apenas lo aprendes)

gather:                      # [ES] recolectar en la zona actual
  minutes: 4
  amount: [1, 3]             # [ES] unidades por recolección (más 1 cada 3 niveles de zona)
  encounter_scale: 0.4       # [ES] probabilidad de pelea = peligro del bioma × esto
  own_land_bonus: 1.0        # [ES] D-87 daba 1,5 (+50 % al recolectar en el territorio de tu campamento). D-309 (confirmada por el dueño el 20-oct-2026, E-217): la 🌾 cosecha de la muralla (bloque harvest) lo REEMPLAZA, así que desde la 0.49 vale 1,0 (sin bono). La clave queda (la lee GameService._gather_step con las ⚒️ Herramientas encima); no volver a subirla sin el dueño (D-239.3: nada de bonos de farmeo aparte)
  xp_per_step: 14            # [ES] D-108: experiencia por recolección (× nivel de la zona, como matar): solo recolectando también se llega al nivel 100, al ritmo de explorar y cazar

nodes:                       # [ES] D-181 (confirmada) y D-184 (provisional; números propuestos por Claude, se ajustan en la beta): nodos de recursos del mapa (mapa-infinito-y-viaje.md §1.16). Lugar fijo (semilla del mundo), igual para todos; su tipo se descubre al llegar a su zona
  stretch: 6                 # [ES] el mapa se parte en tramos de 6 × 6 zonas (como las mazmorras)...
  count: [2, 3]              # [ES] ...y cada tramo tiene 2 o 3 nodos (D-171: "2 o 3 iconos de nodos por tramo"; en un mapa de 13 × 13, unos 10 a 12). Cambiar stretch, count o spacing MUEVE los nodos (lo descubierto queda guardado)
  spacing: 1                 # [ES] dos nodos nunca quedan pegados (a 1 zona o menos), tampoco entre tramos vecinos
  min_lejania: 1             # [ES] desde qué Lejanía hay nodos. Nunca en el Claro (ni en todo su territorio posible), la guarida del Guardián ni la entrada de una mazmorra; sí dentro del territorio de un campamento de jugadores (D-87: elegir zonas con buenos nodos)
  own_share: 0.6             # [ES] 6 de cada 10 nodos son de un recurso propio del terreno que trae la zona; los demás, del más fuerte de la zona (nunca del 🐟 pescado)
  yield_mult: 2.0            # [ES] E-124: cada unidad de su recurso que recolectas ahí vale 2 (rinde el doble)...
  stock_mult: 0.5            # [ES] ...y lo agota la mitad (cada recolección baja stock.per_unit × 0,5)...
  rare_chance: 0.05          # [ES] ...y cada vuelta de recolección ahí tiene 5 % de dar 1 material raro de su terreno (content/biomes.yaml node_rare: 💠 gema en bruto o 🌸 flor de luna), con sorteo propio
  hint_radius: 2             # [ES] el héroe sabe de un nodo si recuerdas una zona a 2 o menos de él (D-223: el 🗺️ Mapa ya no lo dibuja); de qué es (el emoji de su recurso) lo sabes solo al LLEGAR a su zona (D-181), para siempre. Explorar alrededor y el 🔭 Reconocer no lo descubren (E-125 abierta)
  map_lines: 2               # [ES] cuántos nodos lista el 🗺️ Mapa debajo de los cuadritos (los más cercanos). D-223 (0.30.2): sin uso, el mapa no lista nada; queda hasta E-207

hunt:                        # [ES] D-106 (provisional): 🏹 Cazar en la zona (solo pelear: sin exploración ni recursos) y 🏹 Partida de caza con los miembros de tu campamento (cacerias.md §0). Números orientativos: se ajustan en la beta
  energy: 2                  # [ES] D-108 (confirmada): cada presa cuesta 2 de energía, así cazar da una experiencia por ⚡ parecida a explorar y recolectar (con 1, cazar llegaría al 100 el doble de rápido). La pelea en sí no gasta (D-78). No hay presas donde el bioma no tiene peligro (el Claro) ni en la guarida del Guardián
  party:                     # [ES] la partida de caza de un campamento de jugadores: solo suma un bono y una cuenta de presas; el combate sigue de 1 contra 1
    minutes: 30              # [ES] cuánto dura desde que se convoca (reloj perezoso: se cierra cuando un miembro del campamento juega después)
    bonus_per_companion: 0.10   # [ES] +10 % de experiencia y de probabilidad de botín en cada presa por cada otro cazador de la partida presente en la zona...
    bonus_cap: 0.30          # [ES] ...hasta +30 % (3 compañeros). Nunca toca las monedas
    prey_per_hunter: 3       # [ES] meta de presas entre todos = 3 × cazadores que se unieron (contando al menos 2)
    min_hunters: 2           # [ES] el premio del final pide al menos 2 cazadores: una partida de uno solo no lo da
    reward: {xp: 40, gold: 20}   # [ES] si juntan la meta, cada cazador con al menos 1 presa gana 40 de experiencia y 20 🥉 (chico: como una presa más)
  batch: [2, 4, 10, 20, 40]  # [ES] D-114: con ⚔️ Peleas automáticas (⚙️ Opciones), cuánta energía gastar cazando en lote (más "todo"); cada presa cuesta hunt.energy, así 4 = 2 presas y 40 = 20. D-351 (0.63.1): el 2 = una sola presa (un 1 no alcanzaría para ninguna)
  batch_minutes: 16          # [ES] D-114: cuánto tarda cada presa del lote (8 min por ⚡, como recolectar). Cazar de a una presa, a mano, sigue siendo enseguida

settlement:                  # [ES] D-98: el Claro es el campamento base y NO crece. La etapa guardada queda fija (decide la posada y las zonas del Claro); "needs" ya no se usa y queda solo como historia. No borrar: los ids de etapa son estables
  stages:                    # [ES] lo que pide cada etapa para subir a la siguiente
    - {id: fogata, needs: {madera: 40, fibra: 30}}
    - {id: campamento, needs: {madera: 120, fibra: 80, piedra: 60}}
    - {id: aldea, needs: {madera: 300, piedra: 250, fibra: 150, pieza_metal: 40}}
    - {id: pueblo, needs: {madera: 700, piedra: 600, pieza_metal: 150, hierba_curativa: 100}}
    - {id: ciudad, needs: {madera: 1500, piedra: 1500, pieza_metal: 400, fibra: 600}}
    - {id: castillo, needs: {}}
  inn_discount_per_stage: 1  # [ES] cada etapa baja 1 💰 la posada (mínimo 1)

tutorial:                     # [ES] D-193: el tutorial viejo ya no se muestra ni avanza (lo reemplazó el camino guiado, bloque guide). Queda para leer Hero.tutorial de los héroes de antes: quien llegó a len(steps) lo terminó y se salta el camino básico (E-133). No borrar ni reordenar
  reward_gold: 5
  reward_xp: 20
  steps: [explore_claro, gather, sell, leave_claro, win_fight, heal, use_places]   # [ES] D-98: "sell" (vender al mercader) reemplazó a "donate" (la obra del Claro ya no existe); el índice de cada héroe no cambia

guide:                        # [ES] D-190 (confirmada) y D-193 (provisional): el camino guiado (pasos y avisos en content/guide.yaml, textos en es_guia.yaml). Números propuestos por Claude: se ajustan en la beta
  reward_gold: 5              # [ES] 🥉 de cada paso con premio (como el tutorial viejo): 10 pasos con premio = 50 🥉
  reward_xp: 20               # [ES] experiencia de cada paso con premio (× el acelerador de 💎): 10 pasos = 200, el nivel 2 (pide 120) y algo más
  veteran_level: 5            # [ES] E-133: un héroe de antes de la 0.29 con este nivel o más (o con el tutorial viejo terminado) se salta el camino básico, sin premio, y sigue recibiendo los avisos nuevos
  found_moves: 2              # [ES] D-190: zonas que hay que pisar fuera del Claro, después del camino básico, antes de "encontraste un buen lugar para tu campamento" (además, el lugar tiene que servir: camps.min_lejania, camps.min_distance)
  energy_low: 10              # [ES] el aviso ⚡ de energía baja sale la primera vez que te quedan esto o menos
  options_kills: 3            # [ES] el aviso ⚙️ de las peleas automáticas sale al llegar a esta cantidad de peleas ganadas (después del paso 🏹 Cazar)

camps:                       # [ES] campamentos que fundan los jugadores lejos del Claro (D-71)
  found_cost: {madera: 20, piedra: 10}
  known_neighbors: 4         # [ES] zonas conocidas de las 8 de alrededor para poder fundar
  min_lejania: 2             # [ES] no se funda pegado al Claro
  min_distance: 2            # [ES] distancia mínima a otro campamento
  stages:                    # [ES] D-87: nombre del campamento según su nivel, hasta castillo
    - {id: campamento, from_level: 1}
    - {id: aldea, from_level: 3}
    - {id: pueblo, from_level: 5}
    - {id: ciudad, from_level: 7}
    - {id: castillo, from_level: 9}
  members_base: 2             # [ES] D-84: la cuenta de antes de la 0.51: miembros que cabían en un campamento de nivel 1 (contando al fundador). Desde la 0.51 (D-327) solo sirve para el piso de los campamentos de antes ("cap_floor") y para una etapa que no esté en members_by_stage
  members_per_level: 2        # [ES] la cuenta de antes: cada nivel más dejaba entrar a 2 personas más (lo mismo que members_base desde la 0.51)
  members_by_stage: {campamento: 10, aldea: 15, pueblo: 25, ciudad: 40, castillo: 50}   # [ES] D-253.1 (confirmada: un solo cupo por etapa, se acaba el doble cupo del campamento y del gremio) y D-327 (0.51, cómo se aplicó; provisional): cuántos miembros caben en cada etapa. La "Casa" de la escalera (5) es el gremio antes del campamento (gremio.members_before_camp). Un campamento de antes de la 0.51 nunca tiene menos que lo que tenía (su "cap_floor": la cuenta de antes, o la del gremio si era mayor). Las 🛖 Cabañas y las 🛏️ Literas suman encima. Sin una etapa aquí, el cupo es la cuenta de antes. Bajar un número no saca a nadie
  grow_cost_per_level: {madera: 15, piedra: 10, fibra: 5}   # [ES] D-81: 🗺️ Agrandar territorio cuesta esto × las zonas que ya tiene (D-304, 0.41: antes × el nivel, que era igual a las zonas; ya no sube el nivel). Lo paga de su mochila el fundador o el 🤝 asistente que elige la zona
  zones_by_stage: {campamento: 3, aldea: 5, pueblo: 9, ciudad: 15, castillo: 25}   # [ES] D-304 (0.41, el dueño confirmó la tabla de E-218): tope de zonas del territorio en cada etapa. Al tope, hay que subir de nivel para agrandar más. Un campamento que ya tenía más zonas las conserva (D-64). Sin una etapa aquí, el tope es el nivel (la regla de antes)
  territory_map_radius: 2    # [ES] D-304: el minimapa de 🗺️ Agrandar territorio: 2 → 5 × 5 cuadritos centrados en el campamento. Más radio alarga el mensaje
  level_up:                  # [ES] D-304 (0.41, pedido del dueño: "debes construir esto, esto y esto para pasar al siguiente nivel, en formato de lista"; obras elegidas por Claude, provisionales): las obras que tienen que estar CONSTRUIDAS para subir A ese nivel. Cada una es de un nivel que el campamento ya tiene (se ve y se construye, D-287). Una obra retirada o que no está en content/camp_upgrades.yaml se salta. Los ids son los de camp_upgrades.yaml
    2: [fogon, empalizada]
    3: [torre_vigia, pozo]
    4: [refugio, granero, trampas]
    5: [ahumadero, perrera, cabanas]
    6: [muralla, huerto]
    7: [braseros]
    8: [enfermeria, biblioteca]
    9: [torres_arqueros, foso]
  level_up_cost_per_level: {madera: 30, piedra: 20, fibra: 10}   # [ES] D-304 (Claude, provisional): ⏫ Siguiente nivel pide además estos materiales × el nivel actual (1→2: 🪵30 🪨20 🌿10; 8→9: 🪵240 🪨160 🌿80). Los aporta cualquier miembro con 🤲 Aportar; lo del 💰 fondo del campamento va primero. Se guarda en "upgrades"."levelup"
  chests_from_level: 6       # [ES] D-92 (provisional): subir de nivel DESDE este nivel también cuesta 🪎 cofres (6→7 es el primero; ciudad y castillo). D-304 (0.41): antes lo pedía agrandar; ahora ⏫ Siguiente nivel
  chests_per_level: 1        # [ES] cofres = esto × (nivel actual − chests_from_level + 1): 6→7 pide 1, 7→8 pide 2, 8→9 pide 3 (6 hasta castillo).
                             # [ES] Los aporta con 🤲 Aportar (de hero.chests) cualquier miembro, entre todos. Subirlo encarece mucho los campamentos grandes (cada cofre = 10 bolsas)
  helpers_per_members: 5      # [ES] D-289 (0.39, el dueño): 🤝 ayudantes del fundador: 1 por cada 5 miembros, y siempre al menos 1 (tope = máx(1, ⌈miembros ÷ 5⌉)). Si el tope baja, los que ya son ayudantes se quedan. D-304 (0.41): en los textos del jugador se llaman 🤝 asistentes (el id sigue siendo helpers). D-327 (0.51, provisional): los asistentes son los oficiales de D-253.4 (aceptan gente); D-253.4 hablaba de 1 oficial cada 2 a 4 escuadras (10 a 20 personas): se queda el 1 cada 5 de D-289 hasta que el dueño diga (E-254)

pantry:                      # [ES] D-93 (provisional): la despensa de los campamentos de jugadores, 1.ª parte de "construir no alcanza" (supervivencia-del-asentamiento.md §0.4, §7.2). El Claro no se mantiene: no tiene dueño (D-95). Números orientativos: se ajustan en la beta
  camp_from_level: 3         # [ES] los campamentos de jugadores, desde el nivel 3 (aldea): despensa chica, capa ligera (§7.2)
  ration_per_day: 1          # [ES] cada residente activo come 1 ración por día real (§4.2)
  active_hours: 24           # [ES] "activo" = tocó un botón en las últimas 24 horas; quien no juega no come (§15.3)
  active_refresh_minutes: 60 # [ES] cada cuánto se renueva la marca de "activo" de un héroe en el registro compartido (ahorra escrituras; margen de 1 hora)
  start_days: 7              # [ES] una despensa nueva empieza con 7 días de comida para todos los miembros del campamento (también al llegar el parche: nadie empieza castigado)
  states: {abundancia: 14, holgada: 7, justa: 3, escasez: 1, hambruna: 0}   # [ES] desde cuántos días enteros de comida rige cada estado; hambruna = menos de 1 día (el campamento no crece)
  xp_per_ration: 2           # [ES] experiencia por cada ración aportada a la despensa del campamento (como settlement.xp_per_unit por material)
  merit_per_ration: 1        # [ES] mérito por cada ración aportada (como la obra común: 1 por material)

raids:                       # [ES] D-99 (provisional): incursiones de los campamentos de jugadores, 2.ª parte de "construir no alcanza" (supervivencia-del-asentamiento.md §0.5, §7.2). El Claro nunca tiene: es el campamento base (D-95, D-98). Números orientativos: se ajustan en la beta
  from_level: 1              # [ES] D-105: desde que fundas el campamento (nivel 1) llega una oleada por semana, con aviso al fundarlo (antes: desde pueblo, nivel 5)
  per_week: 3                # [ES] D-154 (confirmada, entrevista E-38): oleadas por semana real (antes 1 cada 7 días; quizás 5 más adelante). El intervalo es 7 / per_week días (~2 días y 8 horas). Reloj perezoso: llega cuando un miembro juega después de esa hora
  window_minutes: 60         # [ES] cuánto dura el aviso: en ese tiempo cada miembro puede tocar 🛡️ Defender y pelear UNA vez
  grace_minutes: 15          # [ES] si al cerrar la ventana alguien sigue peleando, se lo espera hasta esto para que su pelea cuente
  required_share: 0.5        # [ES] victorias necesarias = la mitad de los miembros activos al llegar, redondeado hacia arriba...
  min_wins: 1                # [ES] ...y nunca menos de 1
  loss_share: 0.25           # [ES] si no alcanzan, la despensa pierde el 25 % de sus raciones y nada más (§7.2, §15)
  enemy_level_bonus: 1       # [ES] el enemigo es del bioma del campamento, con el nivel de su zona + 1 (§6.2: nunca más de + 2)
  defense_weaken_per_point: 0.04   # [ES] D-101: cada punto de 🛡️ Defensa de las mejoras les quita 4 % de vida y de ataque a los atacantes (11 puntos: 44 % menos). Vale también para la Noche de prueba
  defense_floor: 0.5         # [ES] nunca les quita más de la mitad: defender sigue siendo pelear
  night: {source: world, band: noche, from_hour: 19, to_hour: 6, utc_offset_hours: -5}   # [ES] cuándo es de noche para los 🔥 Braseros (+1 de defensa si la oleada llega de noche). D-126 y D-334 (0.58): source "world" = la 🌙 noche del reloj del mundo (world_clock, franja "band"), igual para todos y a la vista en 📍 Zona; source "fixed" = las horas de antes (de from_hour a to_hour en UTC utc_offset_hours: de 19 a 6 en UTC−5, la noche de América). Las horas fijas quedan por si el dueño quiere volver (E-277)
  reward: {xp: 80, gold: 30} # [ES] si se defiende, cada defensor gana 80 de experiencia y 30 🥉, además del premio normal de su pelea
  difficulty:                # [ES] D-153 (confirmada, E-37: "empieza media y sube con el tiempo y el avance; al llegar a castillo, los enemigos ya saben dónde estás y las oleadas son más fuertes"); cómo se aplicó: D-337 (0.61, provisional). Fuerza de la oleada NORMAL = (base + per_level × (nivel − 1) + per_week × semanas desde la fundación, con tope time_cap) × castle_mult en el castillo: vida y ataque de los atacantes, antes de la 🛡️ Defensa. No toca la 🌙 Noche de prueba ni las 🌊 oleadas crecientes (ladder.castle_waves, que llevan su propia fuerza), ni a los monstruos de afuera. Se fija al abrir cada oleada (camp.raid.difficulty). engine/service/raid_difficulty.py; tests/test_dificultad_escalonada.py
    base: 1.0                # [ES] "media": la oleada de siempre (medido en la 0.61 con tools/sim.py: un héroe del nivel del enemigo con el equipo inicial gana el 94-100 % de las primeras oleadas; lo difícil al empezar es juntarse: la mitad de los activos en 60 min). E-284
    per_level: 0.02          # [ES] +2 % por cada nivel del campamento después del 1; cuenta como mucho el de la ciudad (nivel 8: +14 %). Antes de la 0.61 el nivel no cambiaba la oleada (el enemigo es del nivel de la zona + 1). E-285
    per_week: 0.025          # [ES] +2,5 % por cada semana real desde que se fundó (camp.created; un campamento sin esa fecha cuenta desde el parche: camp.difficulty_from). E-285
    time_cap: 0.2            # [ES] la parte del tiempo nunca pasa de +20 % (se llega a las 8 semanas): suave y con tope. Antes del castillo, como mucho ×1,34 (nivel 8 con 8 semanas), menos que la 3.ª oleada creciente (×1,6)
    castle_mult: 1.25        # [ES] en el castillo "los enemigos ya saben dónde estás": la fuerza de la ciudad (nivel 8) × 1,25 (de ×1,52 a las 4 semanas a ×1,68 con el tope). Con las 11 defensas (×0,56) queda en ×0,85-0,94. El ritmo sigue en 3 por semana (D-154, confirmada; E-286)
    labels: {media: 1.0, alta: 1.15, muy_alta: 1.45}   # [ES] el nombre que ve el jugador en la línea ⚔️ Dificultad: media desde ×1, alta desde ×1,15, muy alta desde ×1,45 (textos difficulty.label.<id>)
  trial:                   # [ES] Noche de prueba: la incursión grande antes de castillo (§7.2). Si se pierde no se pierde nada
    to_level: 9              # [ES] crecer a este nivel pide haberla ganado (tiene que coincidir con castillo en camps.stages)
    required_share: 0.5      # [ES] la mitad de los miembros activos de hoy, redondeado hacia arriba...
    min_wins: 10             # [ES] ...y nunca menos de 10 victorias de miembros distintos: el castillo se gana en conjunto. D-122 y la escalera (D-253: "la Noche de prueba con 10 vencedores distintos"); D-327 (0.51): antes 2. Cada miembro pelea una vez, así que son 10 vencedores distintos. Las 5 oleadas crecientes de D-122 están desde la 0.53 en ladder.castle_waves (D-329)
    retry_days: 2            # [ES] si se pierde, se puede volver a convocar a los 2 días (§7.2)
    enemy_level_bonus: 2     # [ES] el enemigo más fuerte del bioma, con el nivel de la zona + 2 (el tope de §6.2)...
    enemy_hp_mult: 2.0       # [ES] ...el doble de vida...
    enemy_attack_mult: 1.3   # [ES] ...y 30 % más de ataque: una versión élite, solo en esa pelea
    reward: {xp: 200, gold: 100}   # [ES] si la ganan, cada defensor gana 200 de experiencia y 100 🥉 (1 🪙)

shop:                        # [ES] mercader del Claro
  sells: [pocion_vida, venda, provisiones]   # [ES] D-93: 🥖 provisiones, comida de emergencia cara (sumidero de monedas, §15.8)
  sell_ratio: 0.5            # [ES] compra materiales a la mitad de su precio
  remedy_sell_ratio: 0.25    # [ES] D-306.5 (0.43, el dueño el 20-oct-2026): hasta que haya mercado entre jugadores, compra pociones y remedios (kind potion y bandage, de la mochila; lo del cinturón no) a un cuarto de su precio, al menos 1: a poco, menos que lo que pagan sus materiales. Nunca más que lo que el mercader cobra (no se gana comprando y vendiendo)
  sell_tiers:                # [ES] D-346 (confirmada por el dueño el 31-oct-2026: "30 % desde cualquier lugar, 50 % en cualquier fogata como hoy, 60 % en tu campamento con el 🏪 Puesto de trueque, 70 % en un castillo") y D-347 (cómo se aplicó; provisional): la venta por niveles (engine/service/sell_tiers.py). Cada número es la parte del precio que paga un MATERIAL en ese lugar. Las otras categorías conservan su precio de la fogata (sell_ratio; las pociones y remedios remedy_sell_ratio) y lo escalan por el mismo factor (nivel ÷ fire): una poción 0,15 a distancia. "fire" tiene que ser igual a sell_ratio (si no, la fogata cambia de precio)
    remote: 0.30             # [ES] 🎒 desde cualquier lugar (💱 Vender de 📦 Recursos, /vender, /v02 lejos de una fogata): paga al momento; lo bajo es el costo de no viajar
    fire: 0.50               # [ES] 🔥 en cualquiera de las 9 fogatas, al 🛒 mercader (igual que antes) y la 🔨 Forja del campamento con el equipo
    camp: 0.60               # [ES] 🏪 en el centro de TU campamento con el Puesto de trueque construido (solo materiales, nunca comida, D-93)
    castle: 0.70             # [ES] 🏰 lo mismo cuando tu campamento es castillo (camps.stages "castillo", nivel 9). Un 40 % más que antes por los materiales: más monedas entran al juego (registro de balance, 0.63)
  weekly_cap: {provisiones: 20}   # [ES] D-125 (confirmada, entrevista E-09): cada jugador compra como mucho 20 🥖 provisiones por semana real; la despensa la llenan los oficios (cocina, caza, pesca). Se cuenta en el store "shop_week"

market:                      # [ES] D-320 (0.46, provisional; D-137 confirmada: una subasta global con transportistas): 🏛️ Mercado entre jugadores (engine/service/market.py; economia.md §3.0). Números de Claude: se ajustan con el informe diario
  tax: 0.05                  # [ES] impuesto del 5 % de cada venta, lo paga quien cobra (el vendedor, o quien le vende a un pedido de compra) y se quema: sumidero en porcentaje (D-27). Redondeo a la unidad más cercana (una venta de menos de 10 🥉 no paga)
  delivery_minutes: 30       # [ES] lo comprado llega a 📦 Entregas a los 30 min (el transportista PNJ de D-137; igual para todos, sin distancia por ahora). Lo que vuelve de una orden cancelada o vencida está listo al instante
  order_days: 7              # [ES] una orden vence a los 7 días (como economía §3); lo que queda vuelve (cosas a 📦 Entregas, monedas a la bolsa)
  max_orders: 10             # [ES] órdenes activas por jugador, ventas y pedidos juntos
  max_units: 500             # [ES] unidades como mucho en una orden
  price_min: 0.25            # [ES] banda de precio obligatoria (D-26, confirmada): de 0,25 × el precio de referencia (items.yaml price; una 💰 bolsa o un 🪎 cofre, lo que cuesta su receta)...
  price_max: 10              # [ES] ...a 10 × ese precio. Contra pasarle monedas a una cuenta alterna con precios absurdos. Más adelante, la banda saldrá del historial de ventas
  price_buttons: [1, 2, 3]   # [ES] los botones de precio rápido del borrador: ×1, ×2 y ×3 del precio de referencia (dentro de la banda)
  ask_buttons: [1, 10, 50]   # [ES] las cantidades rápidas de un pedido de compra (el 2.º es la cantidad con la que empieza)
  per_page: 8                # [ES] líneas por página en las listas (📝 Pedir recursos muestra el doble: son ~40 recursos)
  log_days: 30               # [ES] días que se guarda la cuenta del mercado de cada día ("market_log") para el informe diario

currency:                    # [ES] monedas (D-80, D-85, D-92): 3 comunes que se ganan, bolsas que se cosen, cofres que se arman, diamantes que se compran y credenciales de oficio
  rate: 100                  # [ES] 100 🥉 bronce = 1 🥈 plata; 100 🥈 = 1 🥇 oro. Hero.gold guarda TODO en bronce
  icons: {bronze: "🥉", silver: "🥈", gold: "🥇", bags: "💰", chests: "🪎", gems: "💎", cards: "🪪"}   # [ES] D-85: los iconos que eligió el dueño (🪎 cofre desde D-92; el 💵 billete no entra, P-73)
  bag_recipe: {fibra: 4, pieza_metal: 1}   # [ES] hilo (fibra) y un cierre de metal...
  bag_coins: 100             # [ES] ...más 1 🥈 de plata por bolsa: saca monedas y materiales del juego
  chest_recipe: {bags: 10, madera: 10, pieza_metal: 5}   # [ES] D-92 (provisional): un 🪎 cofre se arma en el Claro con 10 💰 bolsas (salen de hero.bags)
                             # [ES] y madera y metal de la mochila. Paga el crecimiento de los campamentos grandes (camps.chests_from_level). Sumidero grande:
                             # [ES] 1 cofre = 40 de fibra, 15 de metal, 10 de madera y 10 🥈 de plata
  banner_phase: beta         # [ES] el estandarte que se compra ahora es el de beta tester; después de la beta pasar a "premium"
  gem_shop:                  # [ES] D-43: con gemas solo cosméticos y aceleradores, nunca poder
    xp_boost: {gems: 100, xp_mult: 1.5, days: 7}   # [ES] +50 % de experiencia por 7 días (P-66)
    banner: {gems: 150}      # [ES] estandarte único al lado de tu nombre

gear:                        # [ES] equipo y botín (D-77). Capa simple: 7 ranuras, 3 tipos de armadura (cuero, tela y placas: la malla se quitó, D-342), 4 de arma; piezas cada 10 niveles hasta el 100 (D-110)
  slots: [arma, cabeza, armadura, manos, piernas, pies, joya]   # [ES] D-83: armadura = pecho
  off_type_factor: 0.5       # [ES] D-83: puedes ponerte lo que quieras; si no es de tu clase rinde la mitad
  armor_cap: 0.6             # [ES] la defensa total nunca pasa de 60 %
  list_per_page: 8           # [ES] D-299 (0.39.4): cuántas piezas muestra por página la lista de 🔁 Equipar (Claude)
  armor_by_group:            # [ES] qué armadura usa cada clase (como en WoW)
    guerrero: placas
    paladin: placas
    caballero_muerte: placas
    cazador: cuero          # [ES] 0.31 y D-208: ya no hay malla; el Cazador y el Chamán usan cuero. 0.32 (D-233): el Paladín (placa) reemplaza al Chamán; 2 clases por armadura. D-342 (0.62.2): las piezas de malla que quedaban se cambiaron por las de cuero (gear.retired_types)
    chaman: cuero
    evocador: cuero          # [ES] grupo retirado en la 0.31 (D-225); D-342 (0.62.2): era malla, ahora cuero, así ninguna clase usa malla
    picaro: cuero
    druida: cuero
    monje: cuero
    cazador_demonios: cuero
    bardo: cuero
    sacerdote: tela
    mago: tela
    brujo: tela
    nigromante: tela
  weapons_by_group:          # [ES] qué armas usa cada clase; la primera es la del equipo inicial
    guerrero: [espada]
    paladin: [espada, baston]
    caballero_muerte: [espada]
    cazador: [arco, daga]
    chaman: [baston]
    evocador: [baston]
    picaro: [daga, espada]
    druida: [baston, daga]
    monje: [baston, daga]
    cazador_demonios: [espada, daga]
    bardo: [espada, daga]
    sacerdote: [baston]
    mago: [baston]
    brujo: [baston]
    nigromante: [baston, daga]
  rarity_icon: {comun: "⚪", poco_comun: "🟢", raro: "🔵", epico: "🟣"}
  rarity_weight: {comun: 6, poco_comun: 3, raro: 1.2, epico: 0.4}   # [ES] lo raro sale menos
  drop_chance: 0.15          # [ES] probabilidad de soltar una pieza en cada victoria
  high_level_drop: {from_level: 10, chance: 0.10}   # [ES] D-110/D-113 (nuevo): contra enemigos desde el nivel 10 el botín suelta menos (10 % en vez de 15 %) y como mucho 🔵 raro; lo mejor de cada nivel lo fabrican los jugadores (items.yaml, equipo de artesano). Hasta el 9 sigue en 15 %: el artesano todavía no llega
  for_you_chance: 0.7        # [ES] de las piezas que caen, cuántas son de tu tipo (botín "para ti")
  level_window: [4, 1]       # [ES] piezas con nivel requerido entre (nivel del enemigo − 4) y (+1); si la ventana cae entre dos niveles de pieza (van cada 10 desde el 10, D-110), salen las del nivel de pieza más cercano por debajo (engine/hero/gear.py roll_gear)
  start_tier: 1              # [ES] equipo inicial: arma y armadura de tu tipo, nivel 1, ya puestas
  retired_types: {malla: cuero}   # [ES] D-342 (0.62.2, orden del dueño del 24-oct-2026: "la malla la quitamos, dejamos cuero, tela y placa únicamente"): tipo retirado → el que lo reemplaza.
                             # [ES] Una pieza de un tipo retirado nunca sale en el botín, los cofres, el Recuerdo del Guardián ni el equipo inicial (engine/hero/gear.py
                             # [ES] retired_types, engine/world/dungeons.py chest_gear); las que ya tenían los jugadores se cambiaron una vez por su gemela de cuero
                             # [ES] (misma ranura, tier y origen; engine/service/retired_gear.py). Las piezas de malla siguen en items.yaml sin retired: true (las viejas cargan)
  score: {attack: 1, hp: 1, armor: 2}   # [ES] D-115 (fase 2): el puntaje de una pieza para decir si es "⬆️ mejor" que la que llevas: ataque % + vida % + 2 × defensa
                             # [ES] (lo que la pieza te da de verdad: la mitad si no es de tu tipo, más su ✨ encantamiento). La defensa pesa doble: 1 punto de defensa
                             # [ES] quita daño en cada golpe. Es el mismo puntaje que ya usaba la comparación "⬆️/⬇️ Frente a lo que llevas" (engine/hero/gear.py gear_score)

durability:                  # [ES] D-139 (confirmada, E-23: "el equipo se gasta, se repara y un día se rompe, con una duración generosa que dé trabajo a los artesanos") y D-333 (0.57, cómo se aplicó; provisional): la durabilidad de cada pieza de equipo (engine/hero/durability.py, engine/service/repair.py; equipamiento.md §4 y §11). Números de Claude con la recomendación de E-70 (P-93): unas 3 semanas de juego diario por reparación y se rompe tras 5 reparaciones (unos 4 meses). Cuentas en el registro de balance ("el equipo se gasta")
  max: 100                   # [ES] la durabilidad de una pieza nueva (las de antes de la 0.57 no tienen registro: cuentan llenas, D-64)
  wear: {win: 0.15, flee: 0.5, defeat: 1.5}   # [ES] lo que pierde CADA pieza puesta por pelea: ganada, dejada (huir) o perdida (caer). Un día de juego (20 peleas: 18 ganadas, 1 dejada, 1 perdida) = 4,7: 100 duran ~21 días
  low_pct: 0.20              # [ES] el aviso "⚠️ gastada" sale una vez al bajar al 20 % de su máximo (y la pieza se marca ⚠️ en 🛡️ Equipo y en la ficha)
  repair_loss: 4             # [ES] cada reparación le baja el máximo 4 (100 → 96 → 92 → 88 → 84 → 80) y la deja llena en el máximo nuevo
  repairs: 5                 # [ES] reparaciones que aguanta (E-70); después de la última, la próxima vez que llega a 0 se rompe para siempre. La pantalla avisa antes de la última
  masterwork_repairs: 8      # [ES] una ✒️ obra maestra aguanta 8 (dura más: E-274, provisional)
  rank_margin: 10            # [ES] repara el oficio que hace ese tipo de pieza con rango ≥ nivel de la pieza − 10 (al menos 1): la pieza de nivel 3 la repara un rango 1; la de nivel 50, un rango 40
  repair_by: {espada: herreria, daga: herreria, placas: herreria, arco: carpinteria, baston: carpinteria, cuero: peleteria, malla: peleteria, tela: sastreria, joya: joyeria}   # [ES] qué oficio repara cada tipo (el que lo fabrica, content/professions.yaml). malla: queda por si alguna pieza no tuvo gemela (D-342: la malla se quitó y sus piezas se cambiaron por cuero); no molesta
  material: {herreria: lingote, carpinteria: tablon, peleteria: cuero_curtido, sastreria: tela_tejida, joyeria: lingote}   # [ES] el refinado de base que gasta cada reparación
  material_step: 20          # [ES] unidades por reparación: 1 + nivel de la pieza ÷ 20 (nivel 1-19: 1; nivel 100: 6)
  energy: 1                  # [ES] ⚡ por reparación (uno mismo o un encargo)
  xp: 6                      # [ES] experiencia de oficio por reparación × (1 + nivel ÷ 100): de 6 a 12 (6 por ⚡, como toda receta de D-328); la de héroe, como 1 ⚡ de fabricar
  npc_mult: 3                # [ES] el herrero de la 🔥 fogata cobra 3 × lo que valen los materiales (lingote 13, tablón 7, cuero y tela 7): la espada de nivel 3, 39 🥉; la pieza de nivel 100, 234 🥉. Siempre más caro que un artesano
  order_mult: 2              # [ES] un 📜 encargo de reparación paga al artesano 2 × lo que valen los materiales (D-140: los materiales que pone, más su mano de obra; menos el impuesto del mercado, market.tax)
  order_days: 7              # [ES] un encargo vence a los 7 días: las monedas vuelven solas

craft_order:                 # [ES] D-140 (confirmada, E-24: "le das al artesano los materiales, o le pagas para que los consiga, más su mano de obra; todo servicio entre jugadores se cobra aparte") y D-335 (0.59, cómo se aplicó; provisional): los 📜 pedidos de fabricación (engine/service/craft_orders.py; profesiones.md §0.13). El impuesto (market.tax, sobre todo lo que cobra el artesano), el tope de pedidos abiertos (market.max_orders, contados aparte de las órdenes del mercado), la banda (market.price_min y price_max) y el viaje a 📦 Entregas (market.delivery_minutes) son los del 🏛️ Mercado. Cuentas en el registro de balance ("los pedidos de fabricación")
  order_days: 7              # [ES] un pedido vence a los 7 días (como los encargos de reparación y las órdenes del mercado): las monedas vuelven a la bolsa y los materiales a 📦 Entregas
  max_units: 5               # [ES] veces como mucho en un pedido ("1 o un número chico"); se cambia con los botones o escribiendo "x3"
  qty_buttons: [1, 2, 5]     # [ES] los botones de cantidad del borrador
  labor_per_energy: 8        # [ES] la mano de obra sugerida de una vez: 8 🥉 por ⚡ de la receta...
  labor_rank_step: 20        # [ES] ...× (1 + rango de la receta ÷ 20): espada de rango 1 (2 ⚡) 17 🥉; de rango 45 (2 ⚡) 52 🥉; pieza de rango 100 (4 ⚡) 192 🥉. La banda es la del mercado: de 0,25 a 10 veces la sugerida (D-26, contra pasar monedas a otra cuenta)
  labor_buttons: [1, 2, 3]   # [ES] los botones de mano de obra del borrador: ×1, ×2 y ×3 de la sugerida (dentro de la banda)
  station_shown: 3           # [ES] cuántos pedidos que puedes hacer muestra la lista de una estación (🪚 Refinar, 🛠️ Fabricar, 🍲 Cocinar); el resto, en /pedidos

feedback:                    # [ES] D-258 (0.33): 💬 Feedback de ⚙️ Opciones; el bot manda cada mensaje al chat de informes
  max_chars: 1000            # [ES] largo máximo que se guarda de un mensaje
  kinds: [bug, idea, balance, confusing, other]   # [ES] D-275 (0.35, confirmada): tipos que elige el jugador (🐞 Error, 💡 Idea, ⚖️ Balance, ❓ No se entiende, 💬 Otro); sus nombres y palabras en content/locales (feedback.kind, feedback.keywords)
  kind_priority: {bug: high, balance: mid, confusing: mid, idea: low, other: low}   # [ES] D-275: prioridad con la que arranca cada tipo en el chat de informes; el equipo la cambia con 🔴 🟡 🟢

inn:                         # [ES] posada del Claro: pagas, duermes y despiertas con la vida llena
  price: 4
  minutes: 5                 # [ES] sin uso desde la 0.33 (D-259): la posada tarda según la vida que falta (speed, min_minutes)
  speed: 4                   # [ES] D-259 (0.33, pedido del dueño): la vida vuelve 4 veces más rápido que sola: de 0 a llena en 7,5 min desde la 0.38 (regen.hp_full_minutes 30 / 4; antes 1 hora), nunca menos de min_minutes
  min_minutes: 5             # [ES] lo menos que dura aunque falte muy poca vida

guardian:                    # [ES] D-82: el primer Guardián de región (capa simple, en solitario por ahora)
  enemy: raigambre           # [ES] id en enemies.yaml (vida, golpes y fases)
  x: 5                       # [ES] su guarida: Lejanía 5, anillo II (mapa-infinito-y-viaje.md recomienda Lejanía 4-6)
  y: 2
  biome: bosque              # [ES] la guarida siempre es bosque, sea cual sea la semilla del mundo
  cooldown_hours: 24         # [ES] después de vencerlo, cada héroe espera esto para volver a desafiarlo (horas reales)
  repeat_gear_chance: 0.5    # [ES] victorias repetidas: probabilidad de una pieza de botín normal (en peleas comunes: gear.drop_chance)
  memento_source: guardian   # [ES] el Recuerdo se cambia por una pieza con este "source" en items.yaml

guild:                       # [ES] D-97 (provisional): el gremio de un campamento de jugadores (capa simple). Sus miembros son los del campamento. Números orientativos: se ajustan en la beta
  found_coins: 50            # [ES] crear el gremio cuesta 50 🥉 al fundador del campamento (sumidero chico)
  castle_min_level: 5        # [ES] para que el campamento pase a castillo (nivel 8 → 9) su gremio tiene que ser de nivel 5 o más...
  castle_min_members: 10     # [ES] ...y tener 10 miembros o más. Sin gremio, un campamento no llega a castillo. Desde la 0.51 (D-253.2, D-327) no se usa: lo reemplaza ladder.castle_active (40 activos de la semana); vuelve solo si castle_active está en 0
  levels:                    # [ES] cupo de miembros de cada nivel y lo que tienen que hacer entre todos, después de entrar, para subir al siguiente (~×1,6 por nivel). Lo que sobra pasa al nivel siguiente. Desde la 0.51 (D-253.1, D-327) el nivel del gremio ya no da cupo: capacity solo cuenta para el piso de los campamentos de antes ("cap_floor") y para una etapa sin camps.members_by_stage
    - {capacity: 5, needs: {explorations: 40, victories: 20, gathered: 100}}     # [ES] nivel 1 → 2. D-269 (0.36): 4 → 5, el cupo del gremio antes del campamento (gremio.members_before_camp), para que al fundar quepan todos
    - {capacity: 6, needs: {explorations: 65, victories: 32, gathered: 160}}     # [ES] nivel 2 → 3
    - {capacity: 8, needs: {explorations: 100, victories: 50, gathered: 260}}    # [ES] nivel 3 → 4
    - {capacity: 12, needs: {explorations: 165, victories: 80, gathered: 410}}   # [ES] nivel 4 → 5 (el mínimo para castillo)
    - {capacity: 16, needs: {explorations: 260, victories: 130, gathered: 650}}  # [ES] nivel 5 → 6
    - {capacity: 20, needs: {explorations: 420, victories: 210, gathered: 1050}} # [ES] nivel 6 → 7
    - {capacity: 25, needs: {explorations: 670, victories: 335, gathered: 1680}} # [ES] nivel 7 → 8
    - {capacity: 30, needs: {}}                                                  # [ES] nivel 8: el último por ahora. Solo se agregan niveles al final

gremio:                      # [ES] D-269 (confirmada; números del dueño salvo los marcados) y D-274 (provisional): el gremio desde el primer momento, antes de tener campamento. Al fundar, pasa a ser el gremio del campamento (bloque guild de arriba)
  found_coins: 20            # [ES] crear un gremio cuesta 🥉20 (D-269, el dueño). Un gremio por héroe
  members_before_camp: 5     # [ES] caben 5 antes de tener campamento (D-269, el dueño); después manda el cupo del campamento (guild.levels)
  message_max_chars: 200     # [ES] largo máximo de un 📢 mensaje al gremio; lo que pasa se corta (Claude)
  messages_kept: 50          # [ES] cuántos mensajes guarda el chat del gremio (antes 5, que mostraba la pantalla del gremio; D-302, 0.39.4, Claude: 📢 Chat muestra los del último día, ver chat_*)
  chat_hours: 24             # [ES] D-302 (0.39.4, pedido del dueño: "el listado del chat del último día"): 📢 Chat muestra los mensajes de las últimas 24 h
  chat_shown: 20             # [ES] D-302 (Claude): como mucho 20 mensajes en 📢 Chat (los más nuevos, el último abajo)
  chat_max_chars: 3500       # [ES] D-302 (Claude): si los mensajes pasan de 3.500 letras se quitan los más viejos, para que la pantalla no pase el tope de 4.096 de Telegram
  list_shown: 8              # [ES] cuántos gremios muestra 🔎 Buscar gremio de una vez (Claude)
  zones_shown: 8             # [ES] D-282 (0.38, Claude): cuántas zonas muestra 🗺️ Zonas del gremio de una vez (las más cercanas)
  search_min_pct: 50         # [ES] D-296 (0.39.1, pedido del dueño): el 🔎 buscador de recursos solo muestra zonas investigadas al 50 % o más (por ti o por tu gremio)
  search_rich_penalty: 4     # [ES] D-303 (0.41.1, Claude, provisional): el 🔎 buscador pone primero las zonas cercanas Y ricas: cada zona cuenta como si estuviera (1 - riqueza) × 4 zonas más lejos (al 30 %, 2,8 más; al 50 %, 2 más; al 100 %, nada). Con la 🪵 madera en todas las zonas, así un bosque a 3 zonas sale antes que una montaña pobre a 1. Con 0, solo la distancia (como en la 0.39.1)
  found_min_members: 2       # [ES] miembros del gremio que tienen que estar en la zona para empezar a fundar (D-269, el dueño)
  found_minutes: 60          # [ES] fundar tarda 60 min con found_min_members presentes; con más, menos: tiempo = 60 × 2 ÷ presentes (4 → 30 min). Con 1, el doble; con nadie, se pausa (D-269, D-274)
  found_floor_minutes: 10    # [ES] nunca menos de 10 min, por más miembros que haya (D-269, el dueño)
  waiting_max: 10            # [ES] D-294 (0.39): número fijo que eligió el dueño; el 10 lo propuso Claude. Cuántos del gremio pueden esperar lugar en el campamento lleno (tienen lo del gremio: depositar, chat, armería, zonas; nada del campamento hasta que el fundador o un ayudante los une)

ladder:                      # [ES] D-253 (confirmada el 17-oct-2026) y D-327 (0.51, cómo se aplicó; provisional): la escalera del asentamiento, 1.ª parte (engine/service/ladder.py; escalera-del-asentamiento.md §0.4). El cupo por etapa está en camps.members_by_stage. Desde la 0.53 (D-329), también las 🌊 oleadas crecientes del castillo (castle_waves, escalera §0.5), y desde la 0.55 (D-331) las 🪖 escuadras de 5 (squads, escalera §0.6)
  idle_warn_days: 25         # [ES] D-327 (propuesta de Claude que estaba en la escalera §4): a los 25 días sin jugar, el aviso "en 5 días liberas tu lugar en …"
  idle_release_days: 30      # [ES] D-253.3 (el dueño): a los 30 días sin jugar, el miembro sale del gremio y del campamento y su lugar queda libre (entra quien espera, D-323). Nunca el fundador. Siempre al menos (30 − 25) días después del aviso. Cuenta desde lo más nuevo entre Hero.seen_at y la primera vez que el barrido lo vio en el campamento: nadie cuenta días de antes del parche. 0 lo apaga
  idle_scan_minutes: 60      # [ES] D-327 (Claude): cada cuánto mira el barrido de tick() (como harvest.scan_minutes)
  castle_active: 40          # [ES] D-253.2 (el dueño: "40 activos con cupo de 50", D-122): miembros que jugaron en la semana para pasar a castillo (la línea "👥 Activos esta semana: N de 40" de ⏫ Siguiente nivel). Reemplaza a guild.castle_min_members; 0 vuelve a la regla de antes
  active_days: 7             # [ES] D-327: "activo" para el castillo = tocó un botón en los últimos 7 días (la escalera §2: "haber jugado en la última semana"; la despensa sigue con sus 24 horas)
  castle_waves:              # [ES] D-122 (confirmada: "defender su estructura anterior durante varias oleadas que van creciendo: si pierde más de las que gana, no aprueba") y D-329 (0.53, cómo se aplicó; provisional, números de Claude): las 🌊 oleadas crecientes del paso a castillo (ladder.py; escalera §0.5). Son las oleadas normales del campamento (raids.per_week, 3 por semana) que llegan mientras está en el nivel anterior al castillo (raids.trial.to_level − 1): empiezan solas, sin botón
    count: 5                 # [ES] cuántas oleadas tiene la serie. 0 apaga la regla (el castillo no las pide)
    pass_wins: 3             # [ES] se aprueba al ganar 3 (la mayoría de 5). Termina apenas se decide: con 3 ganadas, aprobada; con 3 perdidas, ya no se puede y vuelve a empezar después de retry_days
    growth: 0.2              # [ES] cada oleada suma un 20 % a la vida y al ataque de una oleada normal: la 1.ª ×1,2, la 2.ª ×1,4… la 5.ª ×2,0 (raids.py wave_mult). La 🛡️ Defensa del campamento las frena después, como a todas
    retry_days: 3            # [ES] serie perdida: la siguiente empieza con la primera oleada después de 3 días (con 3 por semana, se salta 1 oleada normal para reparar y llenar la despensa). No se pierde nada más que lo de una oleada perdida (raids.loss_share y el daño de D-115)
  squads:                    # [ES] D-253.1 (confirmada: "la escuadra de 5 como unidad para organizar y repartir las tareas", la Forma B; el grupo de 5 de D-246 pasa a ser una escuadra dentro del gremio) y D-331 (0.55, cómo se aplicó; provisional, números de la escalera §3): las 🪖 escuadras del gremio de cada campamento (engine/service/squads.py; escalera §0.6 y §3). Por ahora solo organizan: la 🌙 Noche de prueba y las 🌊 oleadas crecientes muestran cuántas escuadras tuvieron un vencedor, sin cambiar lo que piden (E-266)
    size: 5                  # [ES] D-246 y D-253: la escuadra es el grupo de 5 (justo chain.target_cap: una habilidad de área alcanza a una escuadra entera). Si cambia, cambian cuántas escuadras abre cada campamento (cupo ÷ size); nadie sale por eso y las que ya están se quedan
    by_stage: {campamento: 2, aldea: 3, pueblo: 5, ciudad: 8, castillo: 10}   # [ES] la escalera §3 (1, 2, 3, 5 y 8 hasta la ciudad, 10 en el castillo; el 1 es la "Casa", el gremio de 5 antes del campamento, que no se parte): cuántas escuadras abre cada etapa. Tiene que ser camps.members_by_stage ÷ size (lo cuida tests/test_escuadras.py). Un campamento con más cupo (🛖 Cabañas, 🛏️ Literas o el piso de antes) o con más miembros abre las que hagan falta: escuadras = máx(esto, ⌈cupo ÷ size⌉, ⌈miembros ÷ size⌉), así los dos cupos nunca se contradicen
    name_max_chars: 20       # [ES] D-331 (Claude): largo máximo del nombre que el 🎖️ jefe le pone a su escuadra (se limpia: sin saltos de línea, letras invisibles ni < >)

works:                       # [ES] D-269 (4) y D-274 (4): cada 🔨 mejora del campamento, con sus materiales completos, se construye con el tiempo (🏗️ obra en curso). Antes se terminaba al instante
  minutes_per_level: 60      # [ES] 60 min por nivel de la obra con members_ref miembros dentro del territorio del campamento: tiempo = 60 × nivel × 2 ÷ presentes (D-274, Claude sobre la regla del dueño)
  members_ref: 2             # [ES] con 2 presentes tarda lo de arriba; con 1, el doble; con nadie, se pausa
  floor_minutes: 10          # [ES] nunca menos de 10 min por obra (la misma regla que fundar)

upgrades:                    # [ES] D-101 (provisional): las 🔨 Mejoras de los campamentos de jugadores (catálogo, costos y efectos en content/camp_upgrades.yaml). El Claro no tiene: no crece (D-98). Números orientativos: se ajustan en la beta
  cost_growth: 0.15         # [ES] D-295 (0.39, pedido del dueño: "aumentar los costos a medida que se va subiendo"): cada obra nueva cuesta un 15 % más por cada obra que el campamento ya construyó (la 5.ª ×1,6; la 15.ª ×3,1); el precio queda fijo al activarla y lo empezado antes de la 0.39 no sube. Con esto, las 15 obras más baratas vuelven a costar unas 2.400 unidades, como antes de los edificios de oficio (2.450) (Claude)
  castle_min_built: 15       # [ES] para pasar del nivel 8 al 9 (castillo) el campamento necesita 15 mejoras construidas o más (desde la 0.39 hay 31 para construir y 2 retiradas, D-288: los 13 edificios de oficio cuentan; cost_growth hace que cada obra nueva cueste más, D-295). Se suma a la despensa, los 🪎 cofres y el gremio (D-97). Los castillos que ya existen siguen creciendo
  xp_per_unit: 1             # [ES] experiencia por cada material aportado a una obra o a un estudio del 📚 Conocimiento (las monedas no dan). La obra del Claro daba 2
  merit_per_unit: 1          # [ES] mérito por cada material aportado (como la obra común: 1 por material)
  open_shown: 3              # [ES] cuántas obras activas, con su barra de avance, muestra la pantalla 🔨 Mejoras (todas se ven en 🔨 Obras, de a 2 o 3 por página, y en 🏘️ Servicios)
  type_shown: 3              # [ES] D-288 (0.39, Claude): cuántas obras muestra por página cada tipo de 🏘️ Servicios (🏠 Casas, ⚒️ Oficios, 🛡️ Defensas, 📚 Saber); menos si los botones no entran en 8

armory:                      # [ES] D-290 (0.39, el dueño): ⚔️ Armería del gremio: un cofre de equipo compartido (los miembros dejan armas y armaduras que no usan y otros las toman), desde que existe el gremio
  slots: 30                  # [ES] cuántas piezas caben (Claude)
  log_kept: 10               # [ES] cuántos movimientos (quién dejó o tomó qué) guarda y muestra la pantalla (Claude)

perms:                       # [ES] D-346 (confirmada por el dueño el 31-oct-2026: solo el fundador da permisos, con el código del jugador; cuatro, uno por uno) y D-347 (cómo se aplicó; provisional; números de Claude): los 🔑 permisos del campamento (engine/service/permissions.py)
  announce_days: 7           # [ES] días que un 📣 anuncio (permiso 👥 Gente y chat) queda arriba en 🛡️ Gremio y 📢 Chat
  announce_max_chars: 300    # [ES] largo máximo de un 📣 anuncio; lo que pasa se corta con "…"
  attention_works: 3         # [ES] cuántas obras nombra la línea "🔨 obras que esperan materiales" de 👀 Lo que espera atención

fund_crafts:                 # [ES] D-322 (0.47, pedido del dueño del 21-oct-2026; números de Claude, provisional): el 💰 fondo del campamento primero alimenta las obras activas y ⏫ Siguiente nivel (lo que les falta queda guardado); lo que sobra lo usan los miembros al refinar y fabricar en las estaciones de su campamento (engine/service/gremio.py _fund_pool)
  daily_cap: 40              # [ES] unidades del fondo que cada miembro puede tomar por día real para sus oficios (E-240, P-251). 40 ≈ 13 tablones o un par de piezas de equipo por día
  default_open: true         # [ES] el fondo para oficios empieza 🔓 abierto; el fundador o un 🤝 asistente lo cierra en 💰 Fondos (E-241, P-252)
  log_kept: 20               # [ES] cuántas líneas guarda 📜 Quién usó qué (usos, y quién abrió o cerró)
  log_shown: 10              # [ES] cuántas muestra la pantalla 📜 Quién usó qué

harvest:                     # [ES] D-309 (confirmada por el dueño el 20-oct-2026, E-216 y E-217) y D-325 (cómo se aplicó, Claude, provisional; 0.49): la 🌾 cosecha de la muralla. Con la 🧱 Muralla construida, cada zona del territorio del campamento da sola una parte de lo que vuelve a crecer, al 💰 fondo del campamento ("upgrades"."fund"), nunca a la mochila de nadie. Reemplaza el +50 % de gather.own_land_bonus. Cuentas: engine/world/harvest.py; la entrega: GameService._harvest_tick (desde tick()). Diseño: diseno/09-construccion/escalera-del-asentamiento.md §5.5
  wall: muralla              # [ES] la obra que cierra el territorio (id de content/camp_upgrades.yaml). D-325 (E-247): mientras no exista la muralla por anillos (escalera §5.2), con ella construida TODO el territorio cuenta como cerrado
  share: 0.20                # [ES] D-309 (E-216): el 20 % de lo que vuelve a crecer cada recurso de cada zona por día
  real_regen: false          # [ES] D-325 (E-248): false = sobre lo que vuelve cada recurso sin el ×3 de la 0.42 ni el ⛲ Pozo (stock.regen_per_hour ÷ stock.per_unit × 24 = 24 unidades por día, el número de la pregunta que respondió el dueño): 4,8 por recurso y día, unas 27 por zona (de 4 a 6 recursos). true = lo que vuelve de verdad (stock.regen_mult y el ⛲ Pozo): unas 53 por zona, el doble
  week_days: 7               # [ES] D-325: cada cuántos días llega lo guardado al 💰 fondo, de una vez y con un aviso a los miembros (uno por semana: nada de avisos diarios)
  cap_days: 7                # [ES] D-309: lo guardado no pasa de 7 días de cosecha de cada recurso (si la entrega se atrasa, no se junta más)
  active_days: 7             # [ES] D-309: solo llega si algún miembro jugó (Hero.seen_at) en los últimos 7 días al momento de la entrega; si no, lo de esa semana se pierde (un campamento abandonado no se llena solo)
  scan_minutes: 60           # [ES] cada cuánto mira tick() los campamentos con muralla; una muralla construida antes de la 0.49 empieza a contar como mucho esto antes de que el juego la vea por primera vez

group_missions:              # [ES] D-136 (confirmada: "para abrir cada nivel del campamento el grupo cumple misiones juntos") y D-332 (0.56, cómo se aplicó; Claude, provisional): la 🎯 misión de grupo de cada subida de nivel (las misiones, una por nivel, en content/story.yaml group_missions; el motor en engine/service/group_missions.py; escalera-del-asentamiento.md §0.7). Números de Claude: se ajustan en la beta
  per_member: 0.15           # [ES] la meta de cada misión (su n en story.yaml) crece un 15 % por cada miembro que jugó esta semana después del primero (ladder.active_days): con 5 activos ×1,6; con 10, ×2,35; con 25, ×4,6. Se fija al empezar la misión (al fundar o al subir al nivel de antes) y no cambia después
  members_cap: 40            # [ES] como mucho cuenta 40 activos (×6,85): la meta crece menos que el grupo, así cada uno pone menos cuanto más son
  reward_per_level: {madera: 6, piedra: 4, fibra: 2}   # [ES] el premio chico de D-136 ("se abren los materiales"): al cumplir la misión, el 💰 fondo del campamento recibe esto × el nivel que deja (1 → 2: 🪵6 🪨4 🌿2; 8 → 9: 🪵48 🪨32 🌿16), el 20 % de los materiales de esa subida (camps.level_up_cost_per_level). Nunca va a la mochila de nadie. {} lo apaga

professions:                # [ES] D-109: oficios encadenados, fase 1 (recolectar → refinar → fabricar; catálogo y recetas en content/professions.yaml). Sin tope de oficios (D-57). Números propuestos por Claude: se ajustan en la beta
  # [ES] Experiencia de oficio total para el rango R = base × (R − 1) ^ exponent. Rango 10: 729 · 25: 5.184 · 50: 21.609 · 100: 88.209.
  # [ES] Quien dedica toda su energía a un oficio de refinado o fabricación junta ~240 por día (6 por ⚡): rango 25 en ~3 semanas,
  # [ES] 50 en ~3 meses y 100 en ~1 año (profesiones.md §4: Gran Maestro en un año de juego constante). Recolectando, 1 por unidad.
  recommend_by_armor: {placas: herreria, cuero: peleteria, tela: sastreria}   # [ES] D-271 (0.34, confirmada): el 🧑‍🏫 Entrenador recomienda el oficio que hace la armadura de tu clase (gear.armor_by_group)
  learn_price:                # [ES] D-306.4 (0.43, el dueño el 20-oct-2026, E-222; antes D-257: 🥉20 para todos): 🥉 que cuesta aprender un oficio (su primera receta), según su rama (content/professions.yaml "branch"). Gratis si ya lo practicabas (su experiencia queda). La 🧭 exploración no se aprende. Un oficio con su propio learn_price en professions.yaml usa ese
    craft: 100               # [ES] fabricación (🪑 🔨 ⚗️ 🪡 🦺 🩺 💍 🍲): 🥈1
    enchant: 100             # [ES] ✨ Encantamiento: 🥈1, como la fabricación (D-316, Claude: trabaja el equipo)
    gather: 50               # [ES] recolección (🪓 ⛏️ 🌿 🔪 🎣): 🥉50
    refine: 50               # [ES] refinado (🪚 🔥 💧 🧶 🪣 🗿): 🥉50
    service: 50              # [ES] servicio (🏗️ Construcción): 🥉50, como la recolección (D-316, Claude: no fabrica)
  titles:                    # [ES] D-306.1 (0.43, el dueño el 20-oct-2026, E-228): 🎖️ cada título de oficio se compra en el 🧑‍🏫 Entrenador, como en WoW. Al tope de tu título (rangos 20, 40, 60, 80 y 95: el "from" del título siguiente en content/professions.yaml "ranks", menos 1) el oficio no guarda experiencia hasta comprar el siguiente (D-316: lo ganado en el tope se pierde). Aprendiz viene con el oficio. Quien ya pasaba un tope antes de la 0.43 tiene gratis los títulos hasta su rango (D-64). El 🧭 Explorador (learn: auto) no tiene títulos (D-316)
    oficial: {price: 50, level: 10}        # [ES] 🥉50 y héroe de nivel 10: del rango 21 al 40
    experto: {price: 200, level: 20}       # [ES] 🥈2 y nivel 20: del 41 al 60
    artesano: {price: 1000, level: 30}     # [ES] 🥈10 y nivel 30: del 61 al 80
    maestro: {price: 3000, level: 40}      # [ES] 🥈30 y nivel 40: del 81 al 95
    gran_maestro: {price: 5000, level: 50} # [ES] 🥈50 y nivel 50: del 96 al 100
  skinning:                  # [ES] D-306.5 (0.43, el dueño el 20-oct-2026, E-223): la 🦌 piel era el cuello de botella (~4,4 ⚡ por piel; simulacion-oficios.md §8.6)
    loot_mult: {piel: 2.5}   # [ES] cada bestia suelta 2,5 veces la piel de antes (para todos; la fracción se sortea aparte, sin tocar el resto del botín): de 1-2 a 2,5-5
    xp_per_beast: 3          # [ES] +3 de experiencia de 🔪 Desollador por bestia que suelta carne o piel, además de 1 por unidad (de ~0,5 a ~2 por ⚡, como los demás)
  rank_formula: {base: 9, exponent: 2.0}
  max_rank: 100              # [ES] rango máximo de cada oficio (profesiones.md §4)
  trade_xp_per_coin: 1       # [ES] D-116: 💱 Comercio sube 1 de experiencia por cada 🥉 que cobras vendiendo (la venta base, sin el beneficio)
  gather_xp_per_unit: 1      # [ES] experiencia de oficio por unidad recolectada (o sacada de una bestia, el desollador)
  rank_yield: 0.003          # [ES] cada rango suma 0,3 % de sacar 1 unidad más por unidad recolectada o por vez refinada: rango 50 = 15 %, rango 100 = 30 %
  rare_chance: 0.05          # [ES] desde su rango (professions.yaml "rare", hoy 10), probabilidad por vuelta de recolección con materiales del oficio de encontrar el raro...
  rare_per_rank: 0.0015      # [ES] ...más esto por cada rango arriba de ese: rango 10 = 5 %, 50 = 11 %, 100 = 18,5 %
  hero_xp_per_energy: 20     # [ES] D-108: experiencia de héroe por cada ⚡ al refinar o fabricar, × (1 + 0,15 × (nivel − 1)), con nivel = el menor entre tu nivel
                             # [ES] y tu rango en ese oficio. Recolectar da 14 por ⚡ más las peleas (~20 en promedio): fabricar lleva al 100 en ~2 años, como los otros caminos
  camp_bonus: 0.10           # [ES] D-101: en las estaciones de tu campamento (🧵 Taller, 🔨 Herrería), +10 % de sacar 1 unidad más al refinar
  per_page: 2                # [ES] ya no se usa en 🪚 Refinar / 🛠️ Fabricar desde la 0.46 (D-321: lista con códigos, list_per_page); queda por compatibilidad
  list_per_page: 8           # [ES] D-321 (0.46, pedido del dueño: "formato de listado fácil de entender"): recetas por página en la lista de 🪚 Refinar, 🛠️ Fabricar y 🍲 Cocinar, una línea con código /rN cada una
  make_batch: 5              # [ES] ya no se usa en la receta (D-189: make_amounts); queda por compatibilidad
  make_amounts: [1, 5, 10, 20]   # [ES] D-189 (confirmada): botoncitos de cantidad de cada receta, uno al lado del otro (más "Todo" si alcanza para más)

masterwork:                  # [ES] D-116 (confirmada): ✒️ obra maestra. Al fabricar una pieza de equipo puede salir exclusiva: mejor y con la firma de quien la hizo (profesiones.md §0.4). Números propuestos por Claude: se ajustan en la beta
  # [ES] La probabilidad crece pareja con el rango del oficio que fabrica (rango 50 = la mitad). La 🪑 Carpintería usa su beneficio
  # [ES] (content/professions.yaml perk {masterwork: 0.15}: hasta 15 % en sus arcos y bastones); los demás oficios que hacen equipo, esta base.
  base_chance: 0.05          # [ES] Herrería, Sastrería, Peletería y Joyería: hasta 5 % por pieza al rango 100 (rango 50: 2,5 %). Las pociones y los muebles nunca
  stat_bonus: 0.10           # [ES] la obra maestra da 10 % más en cada bono de la pieza (ataque 0,39 → 0,429)...
  extra:                     # [ES] ...y un bono más según la ranura (se suma): las armas ganan defensa (no la tienen), las armaduras ataque y las joyas vida
    arma: {armor: 0.01}      # [ES] +1 de defensa
    armadura: {attack: 0.02} # [ES] +2 % de ataque
    joya: {hp: 0.02}         # [ES] +2 % de vida
    cabeza: {attack: 0.01}   # [ES] D-115 (fase 2): cabeza, piernas y pies de artesano ganan +1 % de ataque (la mitad que el pecho: son piezas chicas)...
    piernas: {attack: 0.01}
    pies: {attack: 0.01}
    manos: {armor: 0.01}     # [ES] ...y las manos, que ya dan ataque y vida, +1 de defensa
  price_mult: 1.25           # [ES] el mercader paga 25 % más por una obra maestra que por la pieza normal. Con la probabilidad más alta (15 %) vender
                             # [ES] todo lo fabricado rinde en promedio ~3,7 % más; la pieza normal ya vale casi lo mismo que sus materiales (tests/test_masterwork.py)

specs:                       # [ES] D-115 y D-141 (confirmada): 🎓 especializaciones de oficio (red-de-oficios.md §3). Cada oficio tiene 3 (content/professions.yaml "specs"); una al rango 25, otra al 75, nunca las tres. Números propuestos por Claude: se ajustan en la beta
  slots_at: [25, 75]         # [ES] desde qué rango del oficio se abre cada lugar de especialización: la 1.ª al 25, la 2.ª al 75 (nunca una 3.ª: siempre hace falta otro jugador)
  mastery_xp: 7200           # [ES] dominio: la experiencia de oficio que ganas en ese oficio mientras tienes la especialización. Con 7.200 llega al 100 % (~1 mes dedicado, a ~240 por día) y su efecto
                             # [ES] crece parejo de 0 al valor completo. Cambiar de especialización es empezar de cero en la nueva (el dominio de la vieja queda guardado por si vuelves)
  recipe_mastery: 0.25       # [ES] las recetas exclusivas de una especialización se abren con 25 % de dominio (~1 semana dedicada) y el rango que pide la receta
  switch_cost: {base: 100, per_rank: 20}   # [ES] P-105 (recomendación: monedas que suben con el rango): cambiar una especialización por otra cuesta 100 🥉 + 20 🥉 por rango del oficio
                             # [ES] (rango 25: 6 🥈; 50: 11 🥈; 75: 16 🥈; 100: 21 🥈). Elegir la 1.ª (rango 25) y la 2.ª (rango 75) no cuesta nada
  per_page: 2                # [ES] oficios por página en 🎓 Especialización cuando hay más de 3 (4 botones como mucho, D-75)

recipe_tiers:                # [ES] D-306 (confirmada, E-221 y E-222; en el juego desde la 0.44): un tramo de recetas cada 5 rangos, colores de receta como en WoW y 📚 libros de recetas en el 🧑‍🏫 Entrenador. Los números de experiencia y energía son de Claude (D-315, provisional): se ajustan en la beta
  # [ES] Oficios con un tramo cada 5 rangos hasta el 100 (rango 1, 5, 10 ... 100). En ellos rigen los colores (GameService._tiered). Los 5
  # [ES] de equipo desde la 0.44 (la pieza que sale es del nivel del tramo); D-328 (0.52): también los 6 de refinado, la ⚗️ Alquimia, la
  # [ES] 🩺 Medicina y la 🍲 Cocina, con sus recetas hasta el 100 (los bloques refine y consumables de abajo). Todos los oficios con recetas.
  # [ES] tools/recipe_tiers.py escribe en content/professions.yaml el rango, la energía y la experiencia de sus recetas con estos
  # [ES] números: si cambias uno, corre `python tools/recipe_tiers.py` (tests/test_tramos_de_recetas.py avisa si quedó viejo).
  professions: [carpinteria, herreria, sastreria, peleteria, joyeria, aserradero, fundicion, destilacion, tejeduria, curtiduria, canteria, alquimia, medicina, cocina]
  step: 5                    # [ES] un tramo cada 5 rangos; una pieza de nivel N se hace desde el tramo N (las de nivel 3, desde el 1; las de nivel 8, desde el 10)
  colors:                    # [ES] d = tu rango − el rango de la receta. Naranja: experiencia entera; amarilla: la mitad; verde: un cuarto; gris: nada
    - {id: orange, below: 5, factor: 1.0}
    - {id: yellow, below: 10, factor: 0.5}
    - {id: green, below: 15, factor: 0.25}
    - {id: grey, factor: 0.0}
  xp_per_rank: 0.01          # [ES] la experiencia de oficio de una pieza crece con su tramo: base × (1 + 0,01 × rango): 12 en el 1, 18 en el 50, 24 en el 100.
                             # [ES] Con la energía de abajo, un especialista (con los materiales en la mano) llega al 100 en ~11 meses (329 días; antes 368) y tiene que fabricar lo nuevo para subir
  energy_by_rank:            # [ES] ⚡ de cada pieza de equipo según el rango de su receta (los 🪑 muebles y las vendas no cambian)
    - {from: 1, energy: 2}
    - {from: 55, energy: 3}
    - {from: 85, energy: 4}
  books:                     # [ES] E-222: 📚 libros de recetas que vende el 🧑‍🏫 Entrenador, uno por oficio y tramo; abren las recetas de ese rango o más
    - {rank: 25, price: 200}    # [ES] 🥈2
    - {rank: 50, price: 1000}   # [ES] 🥈10
    - {rank: 75, price: 2500}   # [ES] 🥈25 (las de rango 100 piden los tres)
  books_per_page: 2          # [ES] libros a la venta por página en 📚 Libros de recetas cuando hay más de 3 (4 botones como mucho, D-75)
  book_gifts:                # [ES] D-328 (0.52, D-64): quien ya practicaba un oficio recibe gratis, una vez, los libros de los rangos que ya tenía, solo de los
                             # [ES] libros que ese oficio no pedía antes (como el regalo de la 0.44, Hero.books_checked). Hero.book_gifts guarda los ids ya dados
    - id: "0.52"
      professions: {aserradero: [25, 50, 75], fundicion: [25, 50, 75], destilacion: [25, 50, 75], tejeduria: [25, 50, 75], curtiduria: [25, 50, 75], canteria: [25, 50, 75], alquimia: [75], medicina: [75]}
  refine:                    # [ES] D-328 (0.52, Claude, provisional): un refinado mejor por tramo (5, 10 … 100) en cada oficio de refinado, que escribe tools/recipe_tiers.py.
                             # [ES] Cada uno se hace con su refinado de siempre (1 + rango ÷ base_every), su crudo (rango ÷ raw_every: crece en cada tramo) y un catalizador
                             # [ES] de terreno (1 + rango ÷ catalyst_every), con la ⚡ y la experiencia de una pieza de equipo del mismo tramo. Vale lo que sus materiales
                             # [ES] más su ⚡ (como el tablón: 3 maderas + 1). Tramo 5 del tablón: 1 tablón, 1 madera y 1 resina; tramo 100: 3 tablones, 20 maderas y 5 resinas.
                             # [ES] Hoy ninguna receta los pide (solo dan experiencia y se venden): si las piezas de los tramos altos deben pedirlos, E-257 (P-268)
    base_every: 50
    raw_every: 5
    catalyst_every: 25
    lines:                   # [ES] code: los códigos de sus materiales son code + rango ÷ 5 (tablón del tramo 5 = /101). Nunca se cambia (códigos estables, D-243)
      aserradero: {base: tablon, raw: madera, catalyst: resina, code: 100}
      fundicion: {base: lingote, raw: pieza_metal, catalyst: carbon, code: 120}
      destilacion: {base: extracto, raw: hierba_curativa, catalyst: raiz_amarga, code: 140}
      tejeduria: {base: tela_tejida, raw: fibra, catalyst: lino, code: 160}
      curtiduria: {base: cuero_curtido, raw: piel, catalyst: corteza, code: 180}
      canteria: {base: sillar, raw: piedra, catalyst: arena, code: 200}
  consumables:               # [ES] D-328 (0.52, Claude, provisional): ⚗️ pociones, 🩺 remedios y 🍲 platos de cada tramo que no tiene receta (tools/recipe_tiers.py).
                             # [ES] Cada oficio tiene líneas: empiezan en una receta "ancla" escrita a mano y terminan en "to" (rango, unidades por vez, cuánto cura o
                             # [ES] cuántas raciones da, precio y materiales) o, sin "to", antes del ancla siguiente. Cada tramo queda a mitad de camino entre las dos puntas.
                             # [ES] La toxicidad es la del ancla (no cambia qué pociones se juntan en una pelea: tope 100) y lo nuevo va en el lugar del cinturón de su
                             # [ES] ancla (belt_slot): el cinturón no crece. Cuánto curan los tramos altos: E-258 (P-269)
    alquimia:
      code: 220              # [ES] códigos 221 a 240 (225 queda libre: el tramo 25 es la 🍷 poción mayor, /63)
      lines:
        - anchor: pocion_vida      # [ES] rango 1, cura 35 %, toxicidad 40: tramos 5 a 20 (2 por vez, como ella)
          to: {rank: 20, output: 2, heal: 0.45, price: 10, inputs: {extracto: 2, arcilla: 2}}
        - anchor: pocion_mayor     # [ES] rango 25, cura 60 %, toxicidad 60: tramos 30 a 100. En el 100 cura 75 %: con una de vida (40) suma 110 % por pelea (hoy, 95 %)
          to: {rank: 100, output: 1, heal: 0.75, price: 40, inputs: {extracto: 6, arcilla: 2, flor_luna: 3}}
    medicina:
      code: 240              # [ES] códigos 241 a 260 (245 y 250 libres: botiquín /65 y vendaje de maestro /66)
      lines:
        - anchor: unguento         # [ES] rango 1, cura 22 %: tramos 5 a 20 (2 por vez)
          to: {rank: 20, output: 2, heal: 0.32, price: 12, inputs: {extracto: 2, tela_tejida: 2}}
        - anchor: botiquin         # [ES] rango 25, cura 35 %: tramos 30 a 45
          to: {rank: 45, output: 1, heal: 0.47, price: 27, inputs: {extracto: 3, tela_tejida: 2, cuero_curtido: 1}}
        - anchor: vendaje_maestro  # [ES] rango 50, cura 50 %: tramos 55 a 100 (en el 100, 60 %, sin toxicidad como todo remedio)
          to: {rank: 100, output: 1, heal: 0.60, price: 50, inputs: {extracto: 4, tela_tejida: 4, cuero_curtido: 1, flor_luna: 2}}
    cocina:
      code: 260              # [ES] códigos 261 a 280 (265, 270, 275 y 280 libres: los platos de siempre). Sin "to": cada tramo va hacia el plato siguiente; el 🍽️ banquete es el del 100
      lines:
        - anchor: racion_campamento    # [ES] rango 1, 3 raciones
        - anchor: guiso_cazador        # [ES] rango 25, 10
        - anchor: conserva             # [ES] rango 50, 18
        - anchor: festin               # [ES] rango 75, 27
        - anchor: banquete             # [ES] rango 100, 45

auto_fight:                  # [ES] D-258 (0.33): apagadas por ahora (enabled: false). D-114 (confirmada): ⚙️ Opciones de cada jugador y peleas automáticas en los lotes (mapa-infinito-y-viaje.md §1.12.1). Números propuestos por Claude: se ajustan en la beta
  enabled: false             # [ES] D-258 (0.33, pedido del dueño): sin peleas automáticas ni pociones automáticas por ahora; todo lote se corta al salir una pelea y 🏹 Cazar no va en lote. true las devuelve
  defaults: {fights: manual, retreat: 30, potions: true}   # [ES] lo que tiene cada héroe hasta que lo cambia (también los guardados antes): ✋ Manual (el lote se corta y peleas tú), retirarse con menos de 30 % de vida (D-119, entrevista E-02; antes 50), sí usar pociones
  retreat_choices: [30, 50, 70]   # [ES] 🩹 Retirarse con menos de: el botón va pasando por estos % de vida. Al terminar una pelea automática por debajo, el lote se corta; si una pelea sale con la vida ya por debajo, el héroe no pelea solo y la pelea te espera
  max_rounds: 60             # [ES] una pelea automática que no termina en 60 rondas se deja (sin premio ni castigo); el simulador juega 60 (120 contra el Guardián)
  policy:                    # [ES] la forma de jugar "básica pero atenta" (engine/combat/auto.py). La usa también tools/sim.py: cambiar un número cambia todos los números del simulador
    heal_below: 0.45         # [ES] con menos de 45 % de vida usa su habilidad de curar
    potion_below: 0.35       # [ES] con menos de 35 % bebe una poción del cinturón (si 🧪 Pociones está en sí)
    bandage_below: 0.30      # [ES] con menos de 30 % se pone una venda (solo jugando atento, como en las peleas automáticas)
    big_hit: 1.5             # [ES] un golpe avisado con más de 1,5 de potencia es "grande": lo corta, lo esquiva, lo bloquea o se escuda
    dodge_hit: 2.0           # [ES] contra un golpe de 2 o más sin respuesta en la barra, usa 🌀 Esquivar (atento)
    hot_below: 0.8           # [ES] renueva su curación lenta con menos de 80 %
    heal_late_below: 0.6     # [ES] si no hay nada mejor que hacer, se cura con menos de 60 %
    finisher_combo: 3        # [ES] remata con 3 puntos de combo o más

story:                       # [ES] D-117 (provisional): historia y rol, capa simple (historia-y-rol.md §1; misiones, personajes y encargos en content/story.yaml). Números propuestos por Claude: se ajustan en la beta
  xp_per_energy: 20          # [ES] experiencia de una misión por cada ⚡ que pide (story.yaml "energy"), × (1 + 0,15 × (nivel de la misión − 1)), como matar (D-108).
                             # [ES] Es lo mismo que da explorar por ⚡ (~20): mientras haces la historia rindes el doble, pero cada misión se cobra una sola vez.
                             # [ES] El Capítulo 1 (57 ⚡, ~1.500 de experiencia) y un origen (15-18 ⚡, ~400) suman ~1.900: un 16 % de lo que pide el nivel 8 (no es un atajo)
  task_xp_per_energy: 10     # [ES] los encargos del tablón pagan la mitad por ⚡ (se repiten cada día) y escalan con el nivel del héroe: 3 al día suman ~+15 % al ritmo de un día entero de juego
  task_coins_per_level: 0.1  # [ES] las monedas del encargo suben 10 % por nivel del héroe (como el oro de las peleas)
  camp_tasks: 2              # [ES] encargos de campamento por semana (entre todos los miembros); premio en story.yaml camp_tasks
  ranks:                     # [ES] rangos de reputación con cada facción: desde cuántos puntos rige cada uno. Ids estables (los premios de rango los usan)
    - {id: mal_visto, from: -1000000}   # [ES] menos de 0: la facción te mira con desconfianza (los personajes lo dicen); no quita nada
    - {id: desconocido, from: 0}
    - {id: conocido, from: 100}         # [ES] se llega en el Capítulo 1 con la facción que más ayudaste
    - {id: apreciado, from: 300}        # [ES] encargos: +10 por encargo, uno por facción al día → ~3-4 semanas
    - {id: honrado, from: 700}
    - {id: heroe, from: 1500}           # [ES] meta larga: varios meses de encargos con esa facción (el juego es largo por la historia, D-117)
  bio_max: 200               # [ES] largo máximo de la biografía que escribes con /bio (en caracteres)
  toast_max: 80              # [ES] largo máximo del brindis de /brindar
  journal_max: 200           # [ES] entradas que guarda el 📔 Diario de cada héroe (las más viejas se borran)
  journal_shown: 12          # [ES] entradas que muestra 📔 Diario (las últimas)
  card_shown: 5              # [ES] entradas en la tarjeta que ven los demás (/diario <nombre> y 📣 Mostrar)
  gesture_seconds: 60        # [ES] /saludar, /brindar y 📣 Mostrar: una vez por minuto como mucho (no llenar el chat de nadie)
  emblem_min_rank: 5         # [ES] desde qué rango de oficio aparece el emblema del oficio junto a tu nombre (🩺 Lyra)
  npc_page: 3                # [ES] personajes por página en 🧑 Personajes (4 botones como mucho, D-75)
  origin_page: 3             # [ES] orígenes por página al elegir el tuyo (4 botones como mucho)

enchanting:                  # [ES] D-115 (fase 2 de la red de oficios, lado del equipo; provisional): ✨ Encantamiento (profesiones.md §0.5). Desencantar destruye una pieza de equipo y da esencias (el gran sumidero de equipo); encantar gasta esencias y un material de otro oficio para darle a una pieza un bono chico. Números propuestos por Claude: se ajustan en la beta
  profession: encantamiento  # [ES] id del oficio en content/professions.yaml (su experiencia va en Hero.professions; su beneficio {disenchant} da hasta +30 % de esencias al rango 100)
  essence: esencia           # [ES] id de la ✨ esencia (content/items.yaml): sale de toda pieza desencantada
  major_essence: esencia_mayor   # [ES] id de la 🔮 esencia mayor: sale solo de piezas 🟣 épicas
  disenchant:
    energy: 1                # [ES] ⚡ por pieza desencantada (D-78: toda acción fuera del combate gasta energía), como refinar
    xp: 6                    # [ES] experiencia de oficio por pieza (6 por ⚡, como los demás oficios)
    by_rarity: {comun: 1, poco_comun: 2, raro: 3, epico: 4}   # [ES] ✨ esencias por pieza según su rareza...
    per_levels: 20           # [ES] ...+1 por cada 20 niveles de la pieza (una 🔵 rara del nivel 100 da 8; una 🟣 épica del nivel 100, 9)
    major_rarities: [epico]  # [ES] las piezas 🟣 épicas (artesano desde el nivel 8, ✒️ obras maestras, las del Guardián) dan además 1 🔮 esencia mayor
  enchant:
    energy: 2                # [ES] ⚡ por encantamiento, como fabricar una pieza
    xp: 12                   # [ES] experiencia de oficio por encantamiento
    essences: 3              # [ES] ✨ esencias que pide encantar una pieza...
    essences_per_levels: 10  # [ES] ...+1 por cada 10 niveles de la pieza (nivel 1: 3; nivel 50: 8; nivel 100: 13)
    major_from_level: 50     # [ES] las piezas de nivel 50 o más piden también 1 🔮 esencia mayor (sale solo de piezas épicas: el encantador necesita al artesano)
    material_per_levels: 50  # [ES] del material de cada encantamiento pide 1, +1 por cada 50 niveles de la pieza (nivel 100: 3)
  enchants:                  # [ES] uno por ranura (capa simple: la ranura decide cuál, el jugador no elige). El valor sale de tu rango al encantar, parejo de min (rango 1) a max (rango 100) en puntos enteros, y queda guardado
                             # [ES] en la pieza (Hero.gear_enchants). Con las 7 ranuras encantadas al rango 100: +6 % de ataque, +9 % de vida y +4 de defensa (la defensa nunca pasa gear.armor_cap)
    filo: {stat: attack, slots: [arma, manos], min: 0.01, max: 0.03, min_rank: 1, material: lingote}               # [ES] ⚔️ Filo: +1 % de ataque (rangos 1-25), +2 % (26-75), +3 % (76-100); pide 🔩 lingote (Fundición)
    vigor: {stat: hp, slots: [armadura, cabeza, piernas], min: 0.01, max: 0.03, min_rank: 1, material: extracto}   # [ES] ❤️ Vigor: +1 % de vida (1-25), +2 % (26-75), +3 % (76-100); pide 🧴 extracto (Destilación)
    guarda: {stat: armor, slots: [pies, joya], min: 0.01, max: 0.02, min_rank: 25, material: gema_bruta}           # [ES] 🛡️ Guarda: +1 de defensa (rangos 25-50), +2 (51-100); pide 💠 gema en bruto (Minero)

camp_professions:            # [ES] D-115/D-116 (confirmadas): oficios de la fase 2, lado del campamento (red-de-oficios.md §5; profesiones.md §0.4): 🎣 Pescador, 🍲 Cocina, Cantería y 🏗️ Construcción. Sus beneficios (content/professions.yaml "perk") valen para el campamento donde eres miembro, con el MEJOR rango entre sus miembros (no se suman). Números propuestos por Claude: se ajustan en la beta
  fish:                      # [ES] 🐟 el pescado de las zonas con agua (content/biomes.yaml "water": todo el pantano, 3 de cada 10 zonas de bosque y de pradera)
    resource: pescado        # [ES] id del pescado (items.yaml; lo junta el 🎣 Pescador, content/professions.yaml)
    richness: 0.5            # [ES] su peso en la zona (los recursos de tierra van de 0,3 a 1,0): en el pantano, ~1 de cada 4 unidades de una vuelta es pescado. Se agota y vuelve como los demás (stock)
  stone_items: [piedra, sillar]   # [ES] lo que cuenta como "piedra" para el beneficio de la Cantería (las obras piden 15 % menos al rango 100)
  build_profession: construccion  # [ES] id del oficio 🏗️ Construcción (estable: los héroes guardan su experiencia con este id)
  build_xp_per_unit: 1       # [ES] 🏗️ Construcción: experiencia de oficio por cada material crudo aportado a una obra o a la reparación de las defensas; un refinado (🟫 tablón, 🧱 sillar) vale lo crudo que lleva (3).
                             # [ES] Quien junta y aporta todo lo de un día (~150-300 unidades según su nivel) llega al rango 100 en ~1 a 1,5 años, como los demás oficios
  damage:                    # [ES] 🛠️ cada oleada semanal daña las defensas del campamento hasta que las reparen (nunca más que la 🛡️ Defensa construida; la Noche de prueba no daña)
    won: 1                   # [ES] defendida: −1 de 🛡️ Defensa
    lost: 2                  # [ES] perdida: −2 (además de la comida de raids.loss_share)
  maintenance:               # [ES] D-306.5 y D-316 (0.43): 🧱 Mantenimiento, la obra que se repite (el catálogo entero daba como mucho rango 24 de 🏗️ Construcción; simulacion-oficios.md §8.6). En 🔨 Obras desde que el campamento tiene min_built obras construidas; cualquier miembro aporta y, completa, vuelve a empezar
    cost: {madera: 15, piedra: 15, fibra: 10}   # [ES] lo que pide cada vuelta (40 crudo = 40 de experiencia de 🏗️ Construcción, más la experiencia y el mérito de siempre por material). Los beneficios del campamento no la bajan (Claude)
    min_built: 1             # [ES] desde cuántas obras construidas aparece (hay algo que mantener)
  repair_per_point: {tablon: 2, sillar: 2}   # [ES] reparar cada punto dañado pide 2 🟫 tablones y 2 🧱 sillares (Aserradero + Cantería: 12 de lo crudo y 4 ⚡ de refinar). Se aporta entre todos como una obra (🔨 Mejoras → 🔨 Obras → 🛠️ Reparar defensas); 🏗️ Construcción lo baja a la mitad al rango 100
