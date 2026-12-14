"""Fibi science library: fetch studies from PubMed, review them, export approved cards.

  python3 fibi_db.py init
  python3 fibi_db.py fetch "menstrual cycle sleep" --max 10   # adds studies (needs PubMed access)
  python3 fibi_db.py fetch --pmids 12345 67890
  python3 fibi_db.py draft PMID --title ... --takeaway ... --phase luteal --topic sleep --evidence moderate
  python3 fibi_db.py review                                   # approve/reject each pending card
  python3 fibi_db.py export                                   # writes published_cards.json
"""
import argparse, json, sqlite3, sys, urllib.parse, urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

HERE = Path(__file__).parent
DB = HERE / "fibi.db"
EUTILS = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/"
PHASES = ("menstrual", "follicular", "ovulatory", "luteal", "any")
TOPICS = ("rest", "sleep", "energy", "mood", "nutrition", "exercise", "general")

def connect():
    con = sqlite3.connect(DB)
    con.row_factory = sqlite3.Row
    return con

def init():
    with connect() as con:
        con.executescript((HERE / "schema.sql").read_text())
    print("Database ready:", DB)

def get(endpoint, **params):
    url = EUTILS + endpoint + "?" + urllib.parse.urlencode(params)
    with urllib.request.urlopen(url, timeout=30) as r:
        return r.read()

def parse_articles(xml_bytes):
    out = []
    for art in ET.fromstring(xml_bytes).iter("PubmedArticle"):
        pmid = art.findtext(".//MedlineCitation/PMID")
        a = art.find(".//Article")
        abstract = " ".join("".join(t.itertext()).strip() for t in a.findall(".//AbstractText"))
        authors = ", ".join(
            f"{x.findtext('LastName','')} {x.findtext('Initials','')}".strip()
            for x in a.findall(".//Author") if x.findtext("LastName"))
        year = (a.findtext(".//JournalIssue/PubDate/Year")
                or (a.findtext(".//JournalIssue/PubDate/MedlineDate") or "")[:4] or None)
        doi = next((i.text for i in art.findall(".//ArticleId") if i.get("IdType") == "doi"), None)
        out.append(dict(
            pmid=pmid, title="".join(a.find("ArticleTitle").itertext()).strip(),
            authors=authors, journal=a.findtext(".//Journal/Title"),
            year=int(year) if year and year.isdigit() else None, doi=doi,
            pub_types="; ".join(p.text for p in a.findall(".//PublicationType")),
            abstract=abstract))
    return out

def save_studies(rows):
    with connect() as con:
        for r in rows:
            con.execute("""INSERT OR IGNORE INTO studies
              (pmid,title,authors,journal,year,doi,pub_types,abstract)
              VALUES (:pmid,:title,:authors,:journal,:year,:doi,:pub_types,:abstract)""", r)
    return len(rows)

def fetch(query=None, pmids=None, maximum=10):
    if not pmids:
        res = json.loads(get("esearch.fcgi", db="pubmed", retmode="json", retmax=maximum,
                             sort="relevance", term=query))
        pmids = res["esearchresult"]["idlist"]
    if not pmids:
        return print("No results.")
    n = save_studies(parse_articles(get("efetch.fcgi", db="pubmed", retmode="xml", id=",".join(pmids))))
    print(f"Saved {n} studies. Next: write a card with `draft`, then `review`.")

def draft(a):
    if a.phase not in PHASES or a.topic not in TOPICS:
        sys.exit(f"phase must be one of {PHASES}; topic one of {TOPICS}")
    with connect() as con:
        if not con.execute("SELECT 1 FROM studies WHERE pmid=?", (a.pmid,)).fetchone():
            sys.exit("Unknown PMID. Fetch it first.")
        con.execute("""INSERT INTO cards (pmid,title,takeaway,deeper,phase,topic,evidence)
                       VALUES (?,?,?,?,?,?,?)""",
                    (a.pmid, a.title, a.takeaway, a.deeper, a.phase, a.topic, a.evidence))
    print("Draft saved as PENDING. It will not appear in the app until you approve it.")

def review():
    with connect() as con:
        cards = con.execute("""SELECT c.*, s.title st, s.authors, s.journal, s.year, s.pub_types,
                  s.abstract, s.url FROM cards c JOIN studies s USING(pmid)
                  WHERE c.status='pending' ORDER BY c.id""").fetchall()
        if not cards: return print("Nothing pending.")
        for c in cards:
            print("\n" + "=" * 70)
            print(f"STUDY : {c['st']}\n        {c['authors']} | {c['journal']} {c['year']}\n"
                  f"        {c['pub_types']}\n        {c['url']}\nABSTRACT: {c['abstract']}\n")
            print(f"CARD  : {c['title']}\n        {c['takeaway']}\n        {c['deeper'] or ''}\n"
                  f"        phase={c['phase']} topic={c['topic']} evidence={c['evidence']}")
            while True:
                k = input("\n[a]pprove  [r]eject  [s]kip  [q]uit > ").strip().lower()
                if k in "ar" and k:
                    note = input("Note (optional): ") if k == "r" else None
                    con.execute("UPDATE cards SET status=?, reviewed_at=datetime('now'), reviewer_note=? WHERE id=?",
                                ("approved" if k == "a" else "rejected", note, c["id"]))
                    con.commit(); break
                if k == "s": break
                if k == "q": return

def export():
    with connect() as con:
        rows = [dict(r) for r in con.execute("SELECT * FROM published_cards")]
    (HERE / "published_cards.json").write_text(json.dumps(rows, indent=2, ensure_ascii=False))
    print(f"Exported {len(rows)} approved cards.")

if __name__ == "__main__":
    p = argparse.ArgumentParser(); sub = p.add_subparsers(dest="cmd", required=True)
    sub.add_parser("init"); sub.add_parser("review"); sub.add_parser("export")
    f = sub.add_parser("fetch"); f.add_argument("query", nargs="?"); f.add_argument("--pmids", nargs="*"); f.add_argument("--max", type=int, default=10)
    d = sub.add_parser("draft"); d.add_argument("pmid")
    for k in ("title", "takeaway", "phase", "topic", "evidence"): d.add_argument("--" + k, required=True)
    d.add_argument("--deeper")
    a = p.parse_args()
    if a.cmd == "fetch": fetch(a.query, a.pmids, a.max)
    elif a.cmd == "draft": draft(a)
    else: {"init": init, "review": review, "export": export}[a.cmd]()
