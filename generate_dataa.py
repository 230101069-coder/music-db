#!/usr/bin/env python3
"""
Generates sql/02_data.sql for the Music Streaming Database.

Catalog (artists, albums, tracks) = real releases (public information,
durations are approximate album versions).
Users and listens = SYNTHETIC. A fixed random seed makes the output
identical on every run.

Usage:  python3 tools/generate_data.py > sql/02_data.sql
"""
import random
import datetime as dt

SEED = 20261201
rng = random.Random(SEED)

WINDOW_START = dt.date(2026, 6, 1)
WINDOW_END = dt.date(2026, 11, 28)
TOTAL_LISTENS = 4000          # target before the DML script deletes junk rows

GENRES = ["Rock", "Electronic", "Pop", "Hip-Hop", "Jazz", "R&B"]
G = {name: i + 1 for i, name in enumerate(GENRES)}

# (name, country, popularity weight)
ARTISTS = [
    ("Queen", "United Kingdom", 2.5), ("Daft Punk", "France", 2.0),
    ("Adele", "United Kingdom", 2.0), ("Eminem", "USA", 2.0),
    ("Kendrick Lamar", "USA", 2.0), ("Miles Davis", "USA", 0.8),
    ("The Weeknd", "Canada", 3.0),
    ("Taylor Swift", "USA", 3.0), ("Billie Eilish", "USA", 2.0),
    ("Coldplay", "United Kingdom", 2.0), ("Nirvana", "USA", 1.5),
    ("The Beatles", "United Kingdom", 1.8), ("Led Zeppelin", "United Kingdom", 1.3),
    ("Beyonce", "USA", 1.8), ("Rihanna", "Barbados", 1.5),
    ("Drake", "Canada", 2.5), ("Kanye West", "USA", 1.5),
    ("John Coltrane", "USA", 0.6), ("Calvin Harris", "United Kingdom", 1.3),
    ("Avicii", "Sweden", 1.5), ("Dua Lipa", "United Kingdom", 2.0),
    ("Ed Sheeran", "United Kingdom", 2.0), ("Bruno Mars", "USA", 1.8),
    ("Metallica", "USA", 1.2), ("Arctic Monkeys", "United Kingdom", 1.3),
    ("Dave Brubeck", "USA", 0.5), ("SZA", "USA", 1.3),
]
A = {a[0]: i + 1 for i, a in enumerate(ARTISTS)}

# (artist, genre, title, release date, [(track, seconds, explicit)])
ALBUMS = [
    ("Queen", "Rock", "A Night at the Opera", "1975-11-21",
     [("Bohemian Rhapsody", 355, 0), ("You're My Best Friend", 170, 0), ("Love of My Life", 219, 0)]),
    ("Queen", "Rock", "News of the World", "1977-10-28",
     [("We Will Rock You", 122, 0), ("We Are the Champions", 179, 0)]),
    ("Daft Punk", "Electronic", "Discovery", "2001-03-12",
     [("One More Time", 320, 0), ("Digital Love", 298, 0), ("Harder, Better, Faster, Stronger", 224, 0)]),
    ("Daft Punk", "Electronic", "Random Access Memories", "2013-05-17",
     [("Get Lucky", 369, 0), ("Instant Crush", 337, 0)]),
    ("Adele", "Pop", "21", "2011-01-24",
     [("Rolling in the Deep", 228, 0), ("Someone Like You", 285, 0), ("Set Fire to the Rain", 242, 0)]),
    ("Adele", "Pop", "25", "2015-11-20",
     [("Hello", 295, 0), ("When We Were Young", 290, 0)]),
    ("Eminem", "Hip-Hop", "The Marshall Mathers LP", "2000-05-23",
     [("The Real Slim Shady", 284, 1), ("Stan", 404, 1)]),
    ("Eminem", "Hip-Hop", "The Eminem Show", "2002-05-26",
     [("Without Me", 290, 1), ("Sing for the Moment", 339, 1)]),
    ("Kendrick Lamar", "Hip-Hop", "DAMN.", "2017-04-14",
     [("HUMBLE.", 177, 1), ("DNA.", 185, 1), ("LOVE.", 213, 1)]),
    ("Miles Davis", "Jazz", "Kind of Blue", "1959-08-17",
     [("So What", 562, 0), ("Freddie Freeloader", 586, 0), ("Blue in Green", 337, 0)]),
    ("The Weeknd", "R&B", "After Hours", "2020-03-20",
     [("Blinding Lights", 200, 0), ("Save Your Tears", 215, 0), ("In Your Eyes", 237, 0)]),
    # ---- new catalog -------------------------------------------------
    ("Taylor Swift", "Pop", "1989", "2014-10-27",
     [("Shake It Off", 219, 0), ("Blank Space", 231, 0), ("Style", 231, 0), ("Bad Blood", 211, 0)]),
    ("Taylor Swift", "Pop", "Midnights", "2022-10-21",
     [("Anti-Hero", 200, 0), ("Lavender Haze", 202, 0), ("Karma", 204, 0), ("Bejeweled", 194, 0)]),
    ("Billie Eilish", "Pop", "When We All Fall Asleep, Where Do We Go?", "2019-03-29",
     [("bad guy", 194, 0), ("bury a friend", 193, 1), ("when the party's over", 200, 0), ("ilomilo", 156, 0)]),
    ("Billie Eilish", "Pop", "Happier Than Ever", "2021-07-30",
     [("Happier Than Ever", 298, 1), ("Therefore I Am", 174, 1), ("NDA", 195, 1), ("Your Power", 245, 0)]),
    ("Coldplay", "Rock", "Parachutes", "2000-07-10",
     [("Yellow", 269, 0), ("Trouble", 273, 0), ("Shiver", 299, 0), ("Don't Panic", 137, 0)]),
    ("Coldplay", "Rock", "Viva la Vida or Death and All His Friends", "2008-06-12",
     [("Viva la Vida", 242, 0), ("Violet Hill", 222, 0), ("Lost!", 235, 0), ("Strawberry Swing", 249, 0)]),
    ("Nirvana", "Rock", "Nevermind", "1991-09-24",
     [("Smells Like Teen Spirit", 301, 0), ("Come as You Are", 219, 0), ("Lithium", 257, 0),
      ("In Bloom", 254, 0), ("Breed", 183, 0)]),
    ("The Beatles", "Rock", "Abbey Road", "1969-09-26",
     [("Come Together", 259, 0), ("Something", 182, 0), ("Here Comes the Sun", 185, 0),
      ("Octopus's Garden", 171, 0), ("Oh! Darling", 207, 0)]),
    ("Led Zeppelin", "Rock", "Led Zeppelin IV", "1971-11-08",
     [("Black Dog", 296, 0), ("Rock and Roll", 220, 0), ("Stairway to Heaven", 482, 0),
      ("Going to California", 211, 0), ("When the Levee Breaks", 427, 0)]),
    ("Beyonce", "R&B", "Lemonade", "2016-04-23",
     [("Formation", 206, 1), ("Hold Up", 221, 0), ("Sorry", 233, 1), ("Daddy Lessons", 289, 0)]),
    ("Beyonce", "R&B", "Renaissance", "2022-07-29",
     [("Break My Soul", 278, 0), ("Cuff It", 225, 1), ("Alien Superstar", 216, 1), ("Virgo's Groove", 368, 0)]),
    ("Rihanna", "R&B", "Anti", "2016-01-28",
     [("Work", 219, 1), ("Needed Me", 191, 1), ("Kiss It Better", 254, 0), ("Consideration", 161, 1)]),
    ("Drake", "Hip-Hop", "Take Care", "2011-11-15",
     [("Marvins Room", 347, 1), ("Headlines", 235, 1), ("Take Care", 277, 1), ("Crew Love", 208, 1)]),
    ("Drake", "Hip-Hop", "Scorpion", "2018-06-29",
     [("God's Plan", 199, 1), ("In My Feelings", 218, 1), ("Nice for What", 210, 1), ("Nonstop", 238, 1)]),
    ("Kanye West", "Hip-Hop", "My Beautiful Dark Twisted Fantasy", "2010-11-22",
     [("Power", 292, 1), ("Runaway", 548, 1), ("All of the Lights", 300, 1),
      ("Monster", 378, 1), ("Gorgeous", 358, 1)]),
    ("John Coltrane", "Jazz", "A Love Supreme", "1965-02-01",
     [("Acknowledgement", 462, 0), ("Resolution", 440, 0), ("Pursuance", 642, 0), ("Psalm", 427, 0)]),
    ("John Coltrane", "Jazz", "Blue Train", "1958-01-01",
     [("Blue Train", 647, 0), ("Moment's Notice", 566, 0), ("Locomotion", 427, 0)]),
    ("Calvin Harris", "Electronic", "18 Months", "2012-10-26",
     [("We Found Love", 215, 0), ("Sweet Nothing", 212, 0), ("Feel So Close", 206, 0), ("Bounce", 222, 0)]),
    ("Avicii", "Electronic", "True", "2013-09-13",
     [("Wake Me Up", 247, 0), ("Hey Brother", 255, 0), ("Addicted to You", 148, 0),
      ("You Make Me", 233, 0), ("Lay Me Down", 237, 0)]),
    ("Dua Lipa", "Pop", "Future Nostalgia", "2020-03-27",
     [("Don't Start Now", 183, 0), ("Levitating", 203, 0), ("Physical", 194, 0),
      ("Break My Heart", 221, 0), ("Hallucinate", 209, 0)]),
    ("Ed Sheeran", "Pop", "Divide", "2017-03-03",
     [("Shape of You", 234, 0), ("Castle on the Hill", 261, 0), ("Perfect", 263, 0), ("Galway Girl", 170, 0)]),
    ("Bruno Mars", "Pop", "24K Magic", "2016-11-18",
     [("24K Magic", 226, 0), ("That's What I Like", 206, 0), ("Versace on the Floor", 261, 0), ("Finesse", 191, 0)]),
    ("Metallica", "Rock", "Metallica (The Black Album)", "1991-08-12",
     [("Enter Sandman", 331, 0), ("Sad but True", 324, 0), ("Nothing Else Matters", 388, 0),
      ("The Unforgiven", 387, 0), ("Wherever I May Roam", 404, 0)]),
    ("Arctic Monkeys", "Rock", "AM", "2013-09-09",
     [("Do I Wanna Know?", 272, 0), ("R U Mine?", 201, 0),
      ("Why'd You Only Call Me When You're High?", 161, 0), ("Arabella", 207, 0)]),
    ("Dave Brubeck", "Jazz", "Time Out", "1959-12-14",
     [("Take Five", 324, 0), ("Blue Rondo a la Turk", 408, 0), ("Strange Meadowlark", 462, 0),
      ("Three to Get Ready", 324, 0)]),
    ("SZA", "R&B", "SOS", "2022-12-09",
     [("Kill Bill", 154, 1), ("Snooze", 201, 0), ("Good Days", 279, 0), ("Shirt", 181, 1)]),
]

# a few big hits get extra popularity
HITS = {
    "Blinding Lights": 4, "Bohemian Rhapsody": 3.5, "Shape of You": 3, "Rolling in the Deep": 3,
    "bad guy": 3, "Anti-Hero": 3, "Get Lucky": 2.5, "HUMBLE.": 2.5, "God's Plan": 2.5,
    "Levitating": 2.5, "Smells Like Teen Spirit": 2.5, "Wake Me Up": 2.5, "Don't Start Now": 2,
    "Stairway to Heaven": 2, "Shake It Off": 2, "Take Five": 2, "Stan": 2, "Do I Wanna Know?": 2,
    "Enter Sandman": 2, "Hello": 2, "One More Time": 2, "Come Together": 2, "Yellow": 2,
}
# deep cuts that nobody has played (for the "never played" query)
NEVER_PLAYED = {"Strange Meadowlark", "Consideration", "Daddy Lessons", "Octopus's Garden"}

# ---------------------------------------------------------------------
# build catalog tables
# ---------------------------------------------------------------------
tracks = []  # dict: id, album_id, title, sec, expl, artist, genre, weight
for album_id, (artist, genre, _title, _date, trs) in enumerate(ALBUMS, start=1):
    for pos, (t, sec, expl) in enumerate(trs):
        base = rng.lognormvariate(0, 0.45) * (1.5 if pos == 0 else 1.0)
        base *= HITS.get(t, 1.0)
        if t in NEVER_PLAYED:
            base = 0.0
        tracks.append(dict(id=len(tracks) + 1, album_id=album_id, title=t, sec=sec,
                           expl=expl, artist=artist, genre=genre, w=base))

tracks_by_artist = {}
for t in tracks:
    tracks_by_artist.setdefault(t["artist"], []).append(t)
artist_genres = {}
for artist, genre, *_ in ALBUMS:
    artist_genres.setdefault(artist, set()).add(genre)
artist_pop = {a[0]: a[2] for a in ARTISTS}

# ---------------------------------------------------------------------
# users
# ---------------------------------------------------------------------
BASE_USERS = [
    ("aidos_k", "Kazakhstan", "premium", "2024-02-11"),
    ("madina_s", "Kazakhstan", "free", "2024-06-03"),
    ("timur_b", "Kazakhstan", "free", "2025-01-19"),
    ("alina_r", "Russia", "premium", "2024-09-30"),
    ("ivan_p", "Russia", "free", "2025-03-08"),
    ("john_d", "USA", "premium", "2023-11-15"),
    ("emily_w", "USA", "free", "2025-05-22"),
    ("lukas_m", "Germany", "premium", "2024-12-01"),
    ("yuki_t", "Japan", "free", "2025-07-14"),
    ("sofia_g", "France", "premium", "2025-02-27"),
    ("new_listener", "Kazakhstan", "free", "2026-11-20"),
    ("test_account", "USA", "free", "2026-11-01"),
]
NAMES = {
    "Kazakhstan": ["aigerim", "nurlan", "dana", "arman", "aruzhan", "daulet", "zhanar", "yerlan", "asel",
                   "bekzat", "gulnara", "kanat", "amina", "olzhas", "aliya", "sanzhar"],
    "Russia": ["dmitry", "olga", "sergey", "natalia", "pavel", "elena", "maxim", "irina", "artem", "anna"],
    "USA": ["mike", "sarah", "chris", "jessica", "david", "ashley", "ryan", "megan", "tyler", "laura"],
    "Germany": ["felix", "anna", "jonas", "lea", "paul", "mia", "leon", "hannah"],
    "Japan": ["haruto", "sakura", "ren", "aoi", "sota", "yui", "kaito", "mio"],
    "France": ["lucas", "camille", "hugo", "chloe", "louis", "manon", "jules", "lea"],
    "United Kingdom": ["oliver", "amelia", "harry", "isla", "jack", "grace", "george", "emma"],
    "Turkey": ["emre", "elif", "mert", "zeynep", "can", "defne"],
    "Brazil": ["pedro", "julia", "gabriel", "beatriz", "rafael", "larissa"],
    "India": ["arjun", "priya", "rohan", "ananya", "vikram", "neha"],
    "Poland": ["jakub", "zofia", "kacper", "maja", "piotr", "ola"],
    "Uzbekistan": ["javlon", "nilufar", "sardor", "madina", "timur", "dilnoza"],
    "Kyrgyzstan": ["bakyt", "aiperi", "ermek", "nazira", "tilek", "meerim"],
    "Spain": ["pablo", "lucia", "diego", "carla", "alvaro", "sara"],
}
COUNTRY_WEIGHTS = {"Kazakhstan": 30, "Russia": 12, "USA": 12, "Germany": 6, "Japan": 5, "France": 5,
                   "United Kingdom": 6, "Turkey": 4, "Brazil": 4, "India": 4, "Poland": 3,
                   "Uzbekistan": 4, "Kyrgyzstan": 3, "Spain": 2}
LETTERS = "abdefgkmnprstvz"

users = [dict(name=n, country=c, sub=s, reg=dt.date.fromisoformat(d)) for n, c, s, d in BASE_USERS]
used = {u["name"] for u in users}
N_USERS = 100
while len(users) < N_USERS:
    country = rng.choices(list(COUNTRY_WEIGHTS), list(COUNTRY_WEIGHTS.values()))[0]
    name = f"{rng.choice(NAMES[country])}_{rng.choice(LETTERS)}"
    if name in used:
        continue
    used.add(name)
    sub = "premium" if rng.random() < 0.35 else "free"
    r = rng.random()
    if r < 0.85:   # registered before the observation window
        reg = dt.date(2023, 1, 1) + dt.timedelta(days=rng.randint(0, (WINDOW_START - dt.date(2023, 1, 1)).days - 1))
    else:          # joined during the window
        reg = WINDOW_START + dt.timedelta(days=rng.randint(0, (WINDOW_END - WINDOW_START).days - 14))
    users.append(dict(name=name, country=country, sub=sub, reg=reg))
for i, u in enumerate(users, start=1):
    u["id"] = i

# ---------------------------------------------------------------------
# listening behaviour
# ---------------------------------------------------------------------
GENRE_POP = {"Pop": 3, "Rock": 2.5, "Hip-Hop": 2.2, "Electronic": 1.8, "R&B": 1.4, "Jazz": 0.6}
all_days = [WINDOW_START + dt.timedelta(days=i) for i in range((WINDOW_END - WINDOW_START).days + 1)]
day_w = []
for i, d in enumerate(all_days):
    w = 0.8 + 0.5 * i / len(all_days)        # service grows over time
    if d.weekday() >= 5:
        w *= 1.25                            # weekends are busier
    day_w.append(w)
HOUR_W = [1, 1, .7, .5, .5, .5, 1.5, 2.5, 3, 3, 3, 3.5, 4, 4, 3.5, 3.5, 4, 4.5, 6, 7, 7.5, 7.5, 6, 3]


def pick_time(user):
    first = max(0, (user["reg"] - WINDOW_START).days)
    idx = rng.choices(range(first, len(all_days)), day_w[first:])[0]
    hour = rng.choices(range(24), HOUR_W)[0]
    return dt.datetime.combine(all_days[idx], dt.time(hour, rng.randint(0, 59), rng.randint(0, 59)))


def seconds_for(track, premium, allow_click=True):
    r = rng.random()
    if allow_click and r < 0.012:
        return rng.randint(1, 4)                       # accidental click
    skip_p = 0.12 if premium else 0.26
    if r < 0.012 + skip_p:
        return min(track["sec"], rng.randint(5, 29))   # skipped
    if r < 0.012 + skip_p + 0.12:
        return int(track["sec"] * rng.uniform(0.3, 0.9))   # partial listen
    return max(5, track["sec"] - rng.randint(0, 5))    # (almost) full listen


# per-user taste
for u in users:
    k = rng.choices([2, 3, 4], [40, 40, 20])[0]
    if u["sub"] == "premium" and rng.random() < 0.4:
        k = min(5, k + 1)
    genres, pool = [], dict(GENRE_POP)
    while len(genres) < k:
        g = rng.choices(list(pool), list(pool.values()))[0]
        genres.append(g)
        pool.pop(g)
    u["genres"] = set(genres)
    cand = [a for a, gs in artist_genres.items() if gs & u["genres"]]
    favs = set()
    for _ in range(rng.choice([1, 2, 3])):
        favs.add(rng.choices(cand, [artist_pop[a] for a in cand])[0])
    u["artist_w"] = {a: artist_pop[a] * (6 if a in favs else 1) * rng.uniform(0.5, 1.5) for a in cand}

# play counts
special = {"new_listener": 0, "test_account": 14}
weights = {}
for u in users:
    if u["name"] in special or u["name"] == "sofia_g":
        continue
    active_days = (WINDOW_END - max(u["reg"], WINDOW_START)).days + 1
    w = rng.lognormvariate(0, 0.9) * (1.9 if u["sub"] == "premium" else 1.0)
    w *= active_days / len(all_days)
    weights[u["name"]] = w
fixed_total = sum(special.values()) + 56
scale = (TOTAL_LISTENS - fixed_total) / sum(weights.values())
counts = {name: max(1, round(w * scale)) for name, w in weights.items()}

listens = []   # (user_id, track_id, datetime, seconds)


def play_by_artist(u, artist, ts=None, clicks=True):
    t = rng.choices(tracks_by_artist[artist], [x["w"] + 1e-9 for x in tracks_by_artist[artist]])[0]
    if t["w"] == 0:
        return None
    return (u["id"], t["id"], ts or pick_time(u), seconds_for(t, u["sub"] == "premium", clicks), t)


def free_play(u):
    names = list(u["artist_w"])
    for _ in range(20):
        a = rng.choices(names, [u["artist_w"][n] for n in names])[0]
        r = play_by_artist(u, a)
        if r:
            return r


for u in users:
    if u["name"] == "sofia_g":
        # deliberate tie: Adele and Daft Punk 14 plays each, all others fewer
        quotas = [("Adele", 14), ("Daft Punk", 14), ("Dua Lipa", 6), ("Calvin Harris", 5),
                  ("Avicii", 5), ("Taylor Swift", 4)]
        for artist, q in quotas:
            for _ in range(q):
                r = None
                while r is None:
                    r = play_by_artist(u, artist, clicks=False)
                listens.append(r)
        continue
    n = special.get(u["name"], counts.get(u["name"], 0))
    for _ in range(n):
        listens.append(free_play(u))

# ---------------------------------------------------------------------
# force two ties in the track chart (to demonstrate RANK vs DENSE_RANK)
# ---------------------------------------------------------------------
protected = {u["id"] for u in users if u["name"] in ("sofia_g", "test_account")}
test_id = next(u["id"] for u in users if u["name"] == "test_account")


def chart():
    # the chart as Q17 sees it AFTER 03_dml.sql (no test_account, no plays < 5 s)
    c = {}
    for (uid, tid, ts, sec, t) in listens:
        if uid != test_id and sec >= 5:
            c[tid] = c.get(tid, 0) + 1
    return sorted(c.items(), key=lambda x: -x[1])


for top_index in (3, 8):                      # ranks 4-5 and 9-10 become ties
    ch = chart()
    (tid_hi, c_hi), (tid_lo, c_lo) = ch[top_index], ch[top_index + 1]
    surplus = c_hi - c_lo
    cand = [x for x in listens if x[1] == tid_hi and x[0] not in protected and x[3] >= 5]
    for x in rng.sample(cand, surplus):
        listens.remove(x)

listens.sort(key=lambda x: x[2])

# ---------------------------------------------------------------------
# write SQL
# ---------------------------------------------------------------------
def q(s):
    return "'" + s.replace("'", "''") + "'"


out = []
w = out.append
w("-- =====================================================================")
w("-- Music Streaming Database")
w("-- 02_data.sql : sample data (generated by tools/generate_data.py)")
w("-- Catalog = real releases (public info), users and listens = synthetic.")
w("-- Run after 01_schema.sql on an empty database: IDs start from 1.")
w("-- =====================================================================")
w("")
w("INSERT INTO genres (name) VALUES")
w(",\n".join(f"    ({q(g)})" for g in GENRES) + ";")
w("")
w("INSERT INTO artists (name, country) VALUES")
w(",\n".join(f"    ({q(a[0])}, {q(a[1])})" for a in ARTISTS) + ";")
w("")
w("INSERT INTO albums (artist_id, genre_id, title, release_date) VALUES")
w(",\n".join(f"    ({A[a]}, {G[g]}, {q(t)}, DATE '{d}')" for a, g, t, d, _ in ALBUMS) + ";")
w("")
w("INSERT INTO tracks (album_id, title, duration_sec, is_explicit) VALUES")
w(",\n".join(f"    ({t['album_id']:>2}, {q(t['title'])}, {t['sec']}, {'TRUE' if t['expl'] else 'FALSE'})"
             for t in tracks) + ";")
w("")
w("INSERT INTO users (username, country, subscription, registered_at) VALUES")
w(",\n".join(f"    ({q(u['name'])}, {q(u['country'])}, {q(u['sub'])}, DATE '{u['reg']}')" for u in users) + ";")
w("")
w(f"-- {len(listens)} plays between {WINDOW_START} and {WINDOW_END}")
BATCH = 500
for i in range(0, len(listens), BATCH):
    chunk = listens[i:i + BATCH]
    w("INSERT INTO listens (user_id, track_id, listened_at, seconds_played) VALUES")
    w(",\n".join(f"    ({x[0]}, {x[1]}, TIMESTAMP '{x[2]:%Y-%m-%d %H:%M:%S}', {x[3]})" for x in chunk) + ";")
    w("")
print("\n".join(out))
