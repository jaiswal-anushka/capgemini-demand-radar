"""Smoke test: the Streamlit app renders and the main flows run offline."""
from streamlit.testing.v1 import AppTest


def test_app_runs_offline():
    at = AppTest.from_file("../app.py", default_timeout=90)
    at.run()
    assert not at.exception
    labels = {m.label: m.value for m in at.metric}
    assert labels["Pursue"] == "5" and labels["Do not pursue"] == "21"


def test_trap_and_whatif_flows():
    at = AppTest.from_file("../app.py", default_timeout=90)
    at.run()
    at.button(key="ex_0").click().run()
    next(b for b in at.button if b.label == "Interpret and test").click().run()
    assert not at.exception
    at.radio(key="wi_pick").set_value("W7").run()
    next(b for b in at.button if b.label == "Run what-if").click().run()
    assert not at.exception
    changes = [d.value for d in at.dataframe if "change" in d.value.columns]
    assert any("M4" in df["idea"].tolist() for df in changes)
