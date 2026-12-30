from app import get_progress

def test_progress():
    result = get_progress(1)
    assert result["progress"] == 50
