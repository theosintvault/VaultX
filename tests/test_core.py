from pivot_engine.core import pivot_entity


def test_email_entity_pivots():
    result = pivot_entity("analyst@example.org")
    assert result["type"] == "email"
    assert "gravatar hash" in result["pivots"]


def test_explicit_entity_type():
    result = pivot_entity("192.0.2.1", "ip")
    assert result["type"] == "ip"
    assert "reverse dns" in result["pivots"]
