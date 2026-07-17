from database.db import init_db
from services.report_service import print_reports

def test_report_service():
    init_db()

    # Just check that the function runs without crashing
    print_reports()

    assert True
