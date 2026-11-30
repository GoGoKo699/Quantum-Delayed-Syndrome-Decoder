"""Verify mixed-flag sign projectors and memory gaps with exact integers."""

from fractions import Fraction
from itertools import product
from math import prod


DIMENSION = 8
SIGN_DENOMINATOR = 10**8
IDENTITY = tuple(tuple(int(i == j) for j in range(DIMENSION)) for i in range(DIMENSION))

# Rounded sign matrices, stored by upper triangle. Only the 000 and 001
# proposals are needed. Coordinate permutations and simultaneous sign flips
# of the three flags supply the other two representatives.
FINITE_SIGNS = (
    (
        (34346039, 51020036, 51020036, -14750927, 51020036, -14750927, -14750927, -18932717),
        (25158440, -22550746, 42758204, -22550746, 42758204, -45127139, 7345051),
        (25158440, 42758204, -22550746, -45127139, 42758204, 7345051),
        (-13796903, -45127139, 33912283, 33912283, 39987286),
        (25158440, 42758204, 42758204, 7345051),
        (-13796903, 33912283, 39987286),
        (-13796903, 39987286),
        (-68430650,),
    ),
    (
        (12788003, -55106883, 55106883, 6414934, 55106883, 6414934, -6414934, 24550097),
        (10370183, 9241431, 42081652, 9241431, 42081652, 55976416, 3129338),
        (10370183, -42081652, -9241431, 55976416, 42081652, -3129338),
        (-3662922, 55976416, 15948692, -15948692, 52551119),
        (10370183, -42081652, 42081652, -3129338),
        (-3662922, -15948692, 52551119),
        (-3662922, -52551119),
        (-32909786,),
    ),
)
LIMIT_SIGNS = (
    (
        (19807884, 54638897, 54638897, -10512462, 54638897, -10512462, -10512462, -17885327),
        (20824915, -16883759, 40455071, -16883759, 40455071, -52162724, 4076261),
        (20824915, 40455071, -16883759, -52162724, 40455071, 4076261),
        (-7147988, -52162724, 30560686, 30560686, 44455687),
        (20824915, 40455071, 40455071, 4076261),
        (-7147988, 30560686, 44455687),
        (-7147988, 44455687),
        (-60838665,),
    ),
    (
        (8120620, -55534272, 55534272, 4933998, 55534272, 4933998, -4933998, 24675019),
        (8256558, 6577488, 41864350, 6577488, 41864350, 57029285, 1913183),
        (8256558, -41864350, -6577488, 57029285, 41864350, -1913183),
        (-1837326, 57029285, 12996720, -12996720, 53636401),
        (8256558, -41864350, 41864350, -1913183),
        (-1837326, -12996720, 53636401),
        (-1837326, -53636401),
        (-27378316,),
    ),
)


def require(condition, message):
    if not condition:
        raise ArithmeticError(message)


def combine(left, right, a=1, b=1):
    return tuple(
        tuple(a * x + b * y for x, y in zip(row_left, row_right, strict=True))
        for row_left, row_right in zip(left, right, strict=True)
    )


def multiply(left, right):
    columns = tuple(zip(*right, strict=True))
    return tuple(
        tuple(sum(x * y for x, y in zip(row, col, strict=True)) for col in columns)
        for row in left
    )


def kron(left, right):
    return tuple(
        tuple(x * y for x in left_row for y in right_row)
        for left_row in left for right_row in right
    )


def strictly_positive(matrix):
    """Apply Sylvester's criterion using exact fraction-free elimination."""
    entries = [list(row) for row in matrix]
    previous = 1
    for index in range(len(entries)):
        pivot = entries[index][index]
        if pivot <= 0:
            return False
        for row in range(index + 1, len(entries)):
            for col in range(index + 1, len(entries)):
                numerator = pivot * entries[row][col] - entries[row][index] * entries[index][col]
                entries[row][col], remainder = divmod(numerator, previous)
                require(remainder == 0, "fraction-free pivot must divide exactly")
        previous = pivot
    return True


def square_frobenius(matrix):
    return sum(value**2 for row in matrix for value in row)


def weighted_word(word, single_flags):
    weight = 3 ** (3 - sum(word)) * 2 ** sum(word)
    first, second, third = (single_flags[bit] for bit in word)
    return tuple(tuple(weight * x for x in row) for row in kron(kron(first, second), third))


def toggle(word, index):
    return tuple(bit ^ (i == index) for i, bit in enumerate(word))


def kernel_projection(word, other):
    # The two pure product flag numerators have Gram entries 125 and 27.
    vectors = tuple(
        tuple(
            prod(-1 if bit and coordinate else 1 if coordinate else 2
                 for bit, coordinate in zip(pattern, basis, strict=True))
            for basis in product((0, 1), repeat=3)
        )
        for pattern in (word, other)
    )
    left, right = vectors
    denominator = 125**2 - 27**2
    return (
        tuple(
            tuple(
                denominator * IDENTITY[i][j]
                - 125 * (left[i] * left[j] + right[i] * right[j])
                + 27 * (left[i] * right[j] + right[i] * left[j])
                for j in range(DIMENSION)
            )
            for i in range(DIMENSION)
        ),
        denominator,
    )


def differences(limiting):
    diagonal, off_diagonal, low, flag_denominator = (
        (4, 2, 1, 5) if limiting else (8, 3, 2, 10)
    )
    flags = tuple(((diagonal, sign * off_diagonal), (sign * off_diagonal, low))
                  for sign in (1, -1))
    denominator = 125 * flag_denominator**3
    for second, third in product((0, 1), repeat=2):
        word, other = (0, second, third), (1, 1 - second, 1 - third)
        zeroth = combine(weighted_word(word, flags), weighted_word(other, flags), b=-1)
        if not limiting:
            yield word, zeroth, denominator
            continue

        first = combine(zeroth, zeroth, a=-3, b=0)
        # Keep each prior fixed when differentiating its flag density.
        for index in range(3):
            a = 3 ** (3 - sum(word)) * 2 ** sum(word)
            b = 3 ** (3 - sum(other)) * 2 ** sum(other)
            toggled_word, toggled_other = toggle(word, index), toggle(other, index)
            factors_word = [flags[bit] for bit in toggled_word]
            factors_other = [flags[bit] for bit in toggled_other]
            first = combine(first, kron(kron(*factors_word[:2]), factors_word[2]), b=a)
            first = combine(first, kron(kron(*factors_other[:2]), factors_other[2]), b=-b)
        kernel, kernel_denominator = kernel_projection(word, other)
        compressed = multiply(multiply(kernel, first), kernel)
        yield (
            word,
            combine(zeroth, compressed, a=kernel_denominator**2),
            denominator * kernel_denominator**2,
        )


def sign_proposal(word, seeds):
    orientation = -1 if sum(word) == 2 else 1
    reference = tuple(1 - bit for bit in word) if orientation == -1 else word
    weight = sum(reference)
    triangle = seeds[weight]
    axis = reference.index(1) if weight else 2

    # Swap tensor factor axis with the last factor of the weight-one seed.
    def permuted(index):
        shift = 2 - axis
        return index ^ ((1 << shift) | 1) if ((index >> shift) ^ index) & 1 else index

    return tuple(
        tuple(
            orientation * triangle[min(i, j)][abs(i - j)]
            for j in map(permuted, range(DIMENSION))
        )
        for i in map(permuted, range(DIMENSION))
    )


def certify_case(limiting, jordan_denominator, gain_numerator):
    seeds = LIMIT_SIGNS if limiting else FINITE_SIGNS
    size = DIMENSION**2
    accumulated = tuple((0,) * size for _ in range(size))
    scale = SIGN_DENOMINATOR
    for word, matrix, denominator in differences(limiting):
        sign = sign_proposal(word, seeds)
        left, right = multiply(matrix, sign), multiply(sign, matrix)
        jordan = combine(left, right)
        require(strictly_positive(combine(jordan, IDENTITY, jordan_denominator,
                                         -2 * denominator * scale)),
                f"{word}: Jordan product lower bound")
        involution_defect = combine(multiply(sign, sign), IDENTITY, b=-scale**2)
        require(square_frobenius(involution_defect) * 10**12 < scale**4,
                f"{word}: involution residual")
        commutator = combine(left, right, b=-1)
        require(square_frobenius(commutator) * 10**16 < (denominator * scale)**2,
                f"{word}: commutator residual")
        stacked_map = combine(kron(IDENTITY, sign), kron(sign, IDENTITY), b=-1)
        accumulated = combine(accumulated, multiply(stacked_map, stacked_map))
        print(f"{word}: Jordan bound, involution defect and commutator residual verified")

    # The rank-one trace term lifts the scalar direction. On traceless input
    # the remaining matrix directly checks the squared commutator gain.
    diagonal_directions = {i * (DIMENSION + 1) for i in range(DIMENSION)}
    lifted = tuple(
        tuple(
            2 * 10**6 * value
            + scale**2 * 10**6 * (i in diagonal_directions and j in diagonal_directions)
            - 8 * scale**2 * gain_numerator**2 * (i == j)
            for j, value in enumerate(row)
        )
        for i, row in enumerate(accumulated)
    )
    require(strictly_positive(lifted), "rounded positive-projector commutator gain")
    print(f"Rounded commutator gain exceeds {gain_numerator}/1000")


def main():
    print("Finite point eta=1/8")
    certify_case(limiting=False, jordan_denominator=2000, gain_numerator=232)
    print("First-order limit at eta=0")
    certify_case(limiting=True, jordan_denominator=100, gain_numerator=245)

    finite_gap = Fraction(499, 10**6) * Fraction(2319, 10**4)**2 / 2
    weak_slope = Fraction(9, 1000) * Fraction(24, 100)**2 / 2
    require(finite_gap > Fraction(13, 10**6), "finite logical-risk certificate")
    require(weak_slope > Fraction(25, 10**5), "weak-dephasing risk slope")
    print("Both logical-risk bounds verified")


if __name__ == "__main__":
    main()
