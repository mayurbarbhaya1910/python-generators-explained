# python-generators-explained

Generators let you work with large data without loading it all into memory.
This repo covers the core patterns: infinite sequences, file streaming, batching, and pipelines.

## What's inside

- `count_up` — infinite counter, pull values on demand
- `read_large_file` — stream a file line by line
- `batch` — split any iterable into chunks
- `take` — grab first N items from any generator
- `flatten_generator` — lazily flatten nested lists
- `pipeline` — filter + transform without creating intermediate lists

## The key idea

A regular function collects all results then returns them.
A generator yields one item at a time — uses constant memory no matter how big the data is.

```python
# loads everything into memory
def get_even(numbers):
    return [n for n in numbers if n % 2 == 0]

# yields one at a time
def get_even_gen(numbers):
    for n in numbers:
        if n % 2 == 0:
            yield n
```

## How to run

```bash
pip install -r requirements.txt
python main.py
pytest tests/ -v
```

## Tech stack

- Python 3.11+
- pytest
