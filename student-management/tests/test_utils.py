from utils.validator import validate_email, validate_name, validate_roll_no
from utils.helpers import get_input

def test_validator():
    assert validate_email("abc@example.com")
    assert not validate_email("abc.com")

    assert validate_name("Ashmit")
    assert not validate_name("")

    assert validate_roll_no("R001")
    assert not validate_roll_no("")

def test_helpers():
    assert callable(get_input)
