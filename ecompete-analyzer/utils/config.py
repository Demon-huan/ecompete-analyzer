from pathlib import Path
BASE_DIR = Path(__file__).parent.parent
DATA_DIR = BASE_DIR / "data"
OUTPUT_DIR = BASE_DIR / "output"
DATA_DIR.mkdir(exist_ok=True)
OUTPUT_DIR.mkdir(exist_ok=True)
CATEGORIES = ["手机","笔记本电脑","平板电脑","智能手表","耳机"]
PLATFORMS = ["京东","淘宝","拼多多"]
PRICE_DROP_ALERT_PCT = 15.0
