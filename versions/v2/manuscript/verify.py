from itertools import combinations, permutations, product


def distance(left, right, circumference):
    difference = abs(left - right)
    return min(difference, circumference - difference)


def between(left, middle, right, circumference):
    return (distance(left, middle, circumference)
            + distance(middle, right, circumference)
            == distance(left, right, circumference))


def admissible(word, circumference):
    return not any(between(left, middle, right, circumference)
                   for left, middle, right in combinations(word, 3))


def certify(circumference, step):
    words = [((0,) + tail) for tail in product(range(circumference), repeat=4)
             if admissible((0,) + tail, circumference)]
    expected = {tuple(sign * step * index % circumference for index in range(5))
                for sign in (-1, 1)}
    assert set(words) == expected
    extensions = sum(admissible(word + (last,), circumference)
                     for word in words for last in range(circumference))
    assert extensions == 0

    for word in words:
        for index in range(4):
            left, right = word[index:index + 2]
            assert any(between(left, right, other, circumference)
                       or between(right, left, other, circumference)
                       for other_index, other in enumerate(word)
                       if other_index not in (index, index + 1))

    print(f'C_{circumference}: {circumference**4} normalized five-words tested; '
          f'{len(words)} admissible; {len(words)*circumference} extensions tested, '
          f'{extensions} admissible; {len(words)*4} adjacent-pair obstructions.')


def certify_traversal(circumference, words):
    groups = (0, 0, 1, 1)
    for word in words:
        assert len(set(word)) == 4
        for first, middle, last in permutations(range(4), 3):
            if between(word[first], word[middle], word[last], circumference):
                assert groups[first] == groups[last] != groups[middle]

    assert words[-1] == tuple((column + 1) % circumference for column in words[0])
    for before, after in zip(words, words[1:]):
        assert sorted((end - start) % circumference for start, end in zip(before, after)) == [0, 0, 0, 1]

    rows = list(groups)
    for robot in (2, 3, 0, 1):
        rows[robot] += 1
        assert max(rows[:2]) < min(rows[2:])
    assert rows == [1, 1, 2, 2]

    print(f'C_{circumference}: {len(words)*24} ordered triples tested; '
          f'{len(words)-1} horizontal steps and 4 vertical steps certified.')


if __name__ == '__main__':
    certify(7, 2)
    certify(10, 3)
    certify_traversal(7, ((0, 4, 1, 5), (0, 4, 2, 5), (1, 4, 2, 5), (1, 4, 2, 6), (1, 5, 2, 6)))
    certify_traversal(10, ((0, 5, 1, 6), (0, 5, 2, 6), (0, 5, 2, 7), (1, 5, 2, 7), (1, 6, 2, 7)))
