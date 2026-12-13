import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import app as resolveai

def setup_module():
    resolveai.init_db()

def test_collection_investigation_finds_seeded_mismatch():
    evidence = resolveai.collection_investigation()
    assert evidence["source_of_truth_total"] > evidence["dashboard_total"]
    assert evidence["difference"] > 0
    assert "settled" in str(evidence["excluded_records"])

def test_policy_investigation_does_not_call_policy_a_bug():
    evidence = resolveai.call_policy_investigation()
    assert evidence["configured_cutoff"] == "19:00"
    assert evidence["mandatory"] is True
    assert evidence["classification"] == "configuration"

def test_health_endpoint():
    client = resolveai.app.test_client()
    response = client.get("/api/health")
    assert response.status_code == 200
    assert response.json["status"] == "ok"

def test_conflict_requires_authorised_role():
    client = resolveai.app.test_client()
    rid = resolveai.create_request("Report export requirements")
    with resolveai.db() as con:
        con.execute("INSERT INTO conflicts(id,request_id,topic,statement_a,statement_b,created_at) VALUES(?,?,?,?,?,?)",
                    ("testc01",rid,"format","PDF","CSV",resolveai.now()))
    denied = client.post("/api/conflicts/testc01/decision", json={"role":"requester","decision":"A"})
    assert denied.status_code == 403
    approved = client.post("/api/conflicts/testc01/decision", json={"role":"admin","decision":"A"})
    assert approved.status_code == 200
