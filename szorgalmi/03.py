def pascal_row(n: int) -> list[int]:
    """
    Return the nth row of Pascal's triangle.

    Examples:
        pascal_row(0) -> [1]
        pascal_row(4) -> [1,4,6,4,1]

    Use only lists and calculate level-by-level (the list behaves as a queue, only `[0], pop(0)` and `append` can be used).
    """
    queue = [1]

    for row_len in range(1, n + 1):
        prev = 0
        for _ in range(row_len):
            curr = queue.pop(0)
            queue.append(prev + curr)
            prev = curr
        queue.append(prev)

    return queue

if __name__ == "__main__":
    test_cases = {
        0: [1],
        1: [1,1],
        2: [1,2,1],
        3: [1,3,3,1],
        4: [1,4,6,4,1],
        5: [1,5,10,10,5,1],
        6: [1,6,15,20,15,6,1],
        7: [1,7,21,35,35,21,7,1],
    }

    try:
        for k, expected in test_cases.items():
            actual = pascal_row(k)
            assert actual == expected, f"pascal_row({k}) returned {actual}, expected {expected}"
    except NotImplementedError:
        exit(0)
    except AssertionError as e:
        print(e)
        raise e

    print("All tests passed!")