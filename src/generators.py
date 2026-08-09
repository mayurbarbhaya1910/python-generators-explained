import os


def count_up(start: int, step: int = 1):
    """infinite counter — pull values one at a time"""
    current = start
    while True:
        yield current
        current += step


def read_large_file(filepath: str):
    """read a large file line by line without loading it all into memory"""
    with open(filepath, "r", encoding="utf-8") as f:
        for line in f:
            yield line.rstrip("\n")


def batch(iterable, size: int):
    """yield items in chunks of given size"""
    batch_items = []
    for item in iterable:
        batch_items.append(item)
        if len(batch_items) == size:
            yield batch_items
            batch_items = []
    if batch_items:
        yield batch_items


def take(generator, n: int) -> list:
    """take first n items from any generator"""
    result = []
    for item in generator:
        result.append(item)
        if len(result) >= n:
            break
    return result


def flatten_generator(nested):
    """flatten any depth of nested lists lazily"""
    for item in nested:
        if isinstance(item, (list, tuple)):
            yield from flatten_generator(item)
        else:
            yield item


def pipeline(numbers, multiplier: int = 2, min_value: int = 0):
    """generator pipeline: filter then transform — no intermediate lists created"""
    filtered = (n for n in numbers if n >= min_value)
    transformed = (n * multiplier for n in filtered)
    return transformed
