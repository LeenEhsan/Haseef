import pytest

DATA_ROUTES = [
    "/drugs/records",
    "/drugs/filters",
    "/insurance/records",
    "/medical/records",
    "/notifications",
]


@pytest.mark.parametrize("path", DATA_ROUTES)
def test_data_routes_need_login(client, path):
    assert client.get(path).status_code == 401


@pytest.mark.parametrize("path", DATA_ROUTES)
def test_data_routes_work_after_login(user_client, path):
    response = user_client.get(path)
    assert response.status_code == 200
    assert response.json()


@pytest.mark.parametrize("path", ["/drugs/records", "/insurance/records", "/medical/records"])
def test_no_results_for_an_unknown_date(user_client, path):
    assert user_client.get(path, params={"date": "1999-01-01"}).json()["records"] == []


def test_drug_records_filter_by_date(user_client):
    records = user_client.get("/drugs/records", params={"date": "2025-02-03"}).json()["records"]
    assert records
    assert {r["date"] for r in records} == {"2025-02-03"}


def test_drug_records_filter_by_doctor(user_client):
    doctor = user_client.get("/drugs/filters").json()["doctors"][0]
    records = user_client.get("/drugs/records", params={"doctor": doctor}).json()["records"]
    assert records
    assert {r["doctor_name"] for r in records} == {doctor}


def test_drug_alerts_follow_the_documented_rules(user_client):
    data = user_client.get("/drugs/records").json()
    for r in data["records"]:
        expected = r["quantity"] >= 10 or r["net_amount"] >= 5000 or r["discount"] >= 1000
        assert r["has_alert"] == expected
    assert data["alerts_count"] == sum(r["has_alert"] for r in data["records"])


def test_emergency_category_returns_only_emergency_cases(user_client):
    records = user_client.get(
        "/medical/records", params={"category": "emergency"}
    ).json()["records"]
    assert records
    assert {r["emer_ind"] for r in records} == {"Y"}
