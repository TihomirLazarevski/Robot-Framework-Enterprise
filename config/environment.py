import os
from pathlib import Path
BASE_URL = os.getenv('BASE_URL', 'http://127.0.0.1:8765')
BROWSER = os.getenv('BROWSER', 'chromium')
HEADLESS = os.getenv('HEADLESS', 'true').lower() == 'true'
DB_PATH = str(Path(os.getenv('DEMO_DB', 'demo/catalog.sqlite')).resolve())

BROWSER_CHANNEL = os.getenv(
    'BROWSER_CHANNEL',
    'chrome' if os.name == 'nt' and BROWSER == 'chromium'
    and not os.getenv('CI') else ''
) or None
