from src.logger import get_logger

def test_logger():
    logger = get_logger("test_logger")
    assert logger is not None