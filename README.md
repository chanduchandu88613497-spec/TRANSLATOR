# TRANSLATOR

This small utility translates English text to Kannada.

Install dependencies:

```bash
pip install -r requirements.txt
```

Quick usage:

Translate a string:

```bash
python tra.py --text "hello world"
```

Translate a file (line-by-line) and write output:

```bash
python tra.py --file input.txt --out translated.txt
```

You can also import the `translate` function from `tra.py`:

```python
from tra import translate
print(translate("good morning"))
```
# TRANSLATOR