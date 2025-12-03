def test_diagnostic_root_cause(agents):
    _, _, diag, *_ = agents
    response = diag.run("Why did margin drop last quarter?")
    assert "because" in response.lower()
