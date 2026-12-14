"""Offline test of the PubMed XML parser and approval gate. Uses a made-up test-only record."""
import os, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
import fibi_db

XML = b"""<PubmedArticleSet><PubmedArticle><MedlineCitation><PMID>0000001</PMID><Article>
<Journal><Title>Test Journal</Title><JournalIssue><PubDate><Year>2020</Year></PubDate></JournalIssue></Journal>
<ArticleTitle>Test title</ArticleTitle><Abstract><AbstractText>Test abstract.</AbstractText></Abstract>
<AuthorList><Author><LastName>Doe</LastName><Initials>J</Initials></Author></AuthorList>
<PublicationTypeList><PublicationType>Review</PublicationType></PublicationTypeList></Article></MedlineCitation>
<PubmedData><ArticleIdList><ArticleId IdType="doi">10.0/test</ArticleId></ArticleIdList></PubmedData></PubmedArticle></PubmedArticleSet>"""

fibi_db.DB = fibi_db.Path(tempfile.mkdtemp()) / "t.db"
fibi_db.init()
rows = fibi_db.parse_articles(XML)
assert rows[0]["doi"] == "10.0/test" and rows[0]["year"] == 2020 and rows[0]["authors"] == "Doe J"
fibi_db.save_studies(rows)
with fibi_db.connect() as con:
    con.execute("INSERT INTO cards (pmid,title,takeaway,phase,topic,evidence) VALUES ('0000001','t','x','luteal','sleep','emerging')")
    assert con.execute("SELECT COUNT(*) FROM published_cards").fetchone()[0] == 0   # pending = hidden
    con.execute("UPDATE cards SET status='approved'")
    assert con.execute("SELECT COUNT(*) FROM published_cards").fetchone()[0] == 1   # approved = visible
print("OK")
