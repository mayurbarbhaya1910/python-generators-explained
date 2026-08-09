from src.generators import count_up, take, batch, flatten_generator, pipeline


def main():
    print("infinite counter (first 5):")
    counter = count_up(1, step=2)
    print(take(counter, 5))

    print("\nbatch processing:")
    data = range(10)
    for chunk in batch(data, 3):
        print(f"  batch: {chunk}")

    print("\nflatten nested list:")
    nested = [1, [2, 3], [4, [5, 6]], 7]
    print(list(flatten_generator(nested)))

    print("\ngenerator pipeline (filter >= 3, then multiply by 2):")
    numbers = range(7)
    result = pipeline(numbers, multiplier=2, min_value=3)
    print(list(result))


if __name__ == "__main__":
    main()
