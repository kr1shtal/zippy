# ZipPy

ZipPy - it's a simple link shortener, written in python using FastAPI and Tailwind

## Quick start guide

### 1. Create virtual environment
```bash
python -m venv .venv
```

### 2. Activate env
For Windows:
```bash
.venv/Script/activate
```

For Unix:
```bash
source .venv/bin/activate
```

### 3. Install requirements
```bash
pip install -r requirements.txt
```

### 4. Launch
```bash
uvicorn app.main:app --reload
```

### Format HTML templates
```bash
djlint app\templates --lint --reformat --allow-empty-input --indent 2
```
