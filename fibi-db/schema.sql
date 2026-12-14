-- Fibi science library. Nothing is visible to the app until status = 'approved'.
CREATE TABLE IF NOT EXISTS studies (
  pmid          TEXT PRIMARY KEY,
  title         TEXT NOT NULL,
  authors       TEXT,
  journal       TEXT,
  year          INTEGER,
  doi           TEXT,
  pub_types     TEXT,            -- e.g. "Systematic Review; Meta-Analysis"
  abstract      TEXT,
  url           TEXT GENERATED ALWAYS AS ('https://pubmed.ncbi.nlm.nih.gov/' || pmid || '/') VIRTUAL
);

CREATE TABLE IF NOT EXISTS cards (
  id            INTEGER PRIMARY KEY AUTOINCREMENT,
  pmid          TEXT NOT NULL REFERENCES studies(pmid),
  title         TEXT,            -- short card headline
  takeaway      TEXT,            -- 2-3 sentence plain-language summary
  deeper        TEXT,            -- optional "go deeper" paragraph
  phase         TEXT CHECK (phase IN ('menstrual','follicular','ovulatory','luteal','any')),
  topic         TEXT CHECK (topic IN ('rest','sleep','energy','mood','nutrition','exercise','general')),
  evidence      TEXT CHECK (evidence IN ('strong','moderate','emerging')),
  status        TEXT NOT NULL DEFAULT 'pending'
                CHECK (status IN ('pending','approved','rejected')),
  reviewed_at   TEXT,
  reviewer_note TEXT,
  created_at    TEXT NOT NULL DEFAULT (datetime('now'))
);

-- What the app reads: approved cards only.
CREATE VIEW IF NOT EXISTS published_cards AS
SELECT c.id, c.title, c.takeaway, c.deeper, c.phase, c.topic, c.evidence,
       s.title AS study_title, s.authors, s.journal, s.year, s.doi, s.url
FROM cards c JOIN studies s USING (pmid)
WHERE c.status = 'approved';
