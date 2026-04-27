# greencity-tests

UI automation project for GreenCity Events page using:

- Python
- Selenium WebDriver
- Pytest
- Allure Report
- Page Object Model + Components

## Project structure

```text
greencity-tests/
├── src/
│   ├── pages/
│   │   ├── base_page.py
│   │   └── events_page.py
│   ├── components/
│   │   ├── base_component.py
│   │   ├── header.py
│   │   ├── filter_panel.py
│   │   └── event_card.py
├── tests/
│   └── test_events_page.py
├── conftest.py
├── pytest.ini
└── requirements.txt
```

## Covered test cases

- TC1: Verify filter by Past events
- TC2: Verify reset Past events filter
- TC3: Verify change view between list and card layout
- TC4: Search non-existing value

## Install dependencies

```bash
python -m pip install -r requirements.txt
```

## Run tests

```bash
pytest --alluredir=allure-results
```

## Generate Allure report

```bash
allure serve allure-results
```

## Notes

- Tests use explicit waits (`WebDriverWait`)
- `time.sleep()` is not used
