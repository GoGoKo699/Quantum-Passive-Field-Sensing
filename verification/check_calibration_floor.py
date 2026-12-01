"""Check the sharp calibration converse and binary sensor stencils."""

from cmath import exp, phase
from fractions import Fraction
from functools import reduce
from math import gcd, isclose, lcm, prod, tau


def chebyshev(degree, x):
    previous, current = 1, x
    for _ in range(1, degree):
        previous, current = current, 2 * x * current - previous
    return current


def verify_indistinguishable_fields():
    epsilon = Fraction(1, 200)
    sensor_count = 43
    for degree in range(1, 9):
        for index in range(sensor_count):
            x = Fraction(index, sensor_count - 1)
            base = x**degree / 3 + 2 * x + 1
            separation = epsilon * chebyshev(degree, 2 * x - 1)
            assert abs(separation) <= epsilon
            for sign in (-1, 1):
                field = base + sign * separation
                site_error = -sign * separation
                assert field + site_error == base

        # The order-d forward difference divided by d! times its step
        # to power d recovers the leading coefficient of a degree-d field.
        values = [
            epsilon * chebyshev(degree, 2 * Fraction(j, degree) - 1)
            for j in range(degree + 1)
        ]
        for _ in range(degree):
            values = [right - left for left, right in zip(values, values[1:])]
        leading = values[0] * degree**degree / prod(range(1, degree + 1))
        assert leading == epsilon * 2 ** (2 * degree - 1)
    print("Indistinguishable field pairs and leading coefficients passed for degrees 1–8.")


def interpolation_weights(denominator, numerators):
    nodes = [Fraction(numerator, denominator) for numerator in numerators]
    return [1 / prod(node - other for other in nodes if other != node) for node in nodes]


def digit_classes(radix, degree):
    classes = [[] for _ in range(radix)]
    for integer in range(radix ** (degree + 1)):
        digit_sum = 0
        quotient = integer
        while quotient:
            quotient, digit = divmod(quotient, radix)
            digit_sum += digit
        classes[digit_sum % radix].append(integer)
    return classes


def signed_moments(stencil, degree):
    stencil = tuple(stencil)
    return tuple(
        sum(sign * site**power for site, sign in stencil)
        for power in range(degree + 1)
    )


def check_binary_packing(denominator, numerators, sensor_count, translations):
    degree = len(numerators) - 1
    weights = interpolation_weights(denominator, numerators)
    multiple = lcm(*(weight.denominator for weight in weights))
    integer_weights = [int(multiple * weight) for weight in weights]
    common_divisor = reduce(gcd, map(abs, integer_weights))
    multiplicities = [integer // common_divisor for integer in integer_weights]
    scale = Fraction(multiple, common_divisor)

    radix = max(2, max(map(abs, multiplicities)))
    classes = digit_classes(radix, degree)
    assert [len(group) for group in classes] == [radix**degree] * radix
    moments = {
        tuple(sum(integer**power for integer in group) for power in range(degree + 1))
        for group in classes
    }
    assert len(moments) == 1

    spacing = (sensor_count - translations * radix ** (degree + 1)) // denominator
    base_stencil = []
    for center, multiplicity in zip(numerators, multiplicities):
        sign = 1 if multiplicity > 0 else -1
        for group in classes[:abs(multiplicity)]:
            for offset in group:
                base_stencil.append((center * spacing + translations * offset, sign))

    support_size = sum(map(abs, multiplicities)) * radix**degree
    raw_charge = scale * radix**degree * (denominator * spacing) ** degree
    predicted_moments = (0,) * degree + (raw_charge,)
    used = set()
    for start in range(translations):
        stencil = [(site + start, sign) for site, sign in base_stencil]
        support = {site for site, _ in stencil}
        assert len(support) == support_size
        assert min(support) >= 0 and max(support) < sensor_count
        assert used.isdisjoint(support)
        assert signed_moments(stencil, degree) == predicted_moments
        used.update(support)

    normalized_charge = raw_charge / (sensor_count - 1) ** degree
    assert Fraction(support_size, normalized_charge) == (
        sum(map(abs, weights))
        * Fraction(sensor_count - 1, denominator * spacing) ** degree
    )
    return sum(map(abs, weights))


def verify_binary_interpolation():
    for denominator, numerators, sensor_count in (
        (1, (0, 1), 97),
        (2, (0, 1, 2), 199),
        (4, (0, 1, 3, 4), 4097),
        (4, (0, 1, 2, 3, 4), 300001),
    ):
        degree = len(numerators) - 1
        ideal_bias_factor = check_binary_packing(
            denominator, numerators, sensor_count, translations=7
        )
        if degree <= 3:
            assert ideal_bias_factor == 2 ** (2 * degree - 1)
        else:
            assert ideal_bias_factor == Fraction(512, 3)
    print("Exact interpolation, radix classes, and binary packing passed for degrees 1–4.")


def verify_six_site_cubic():
    squared_bias_factors = []
    for sensor_count, translations in ((101, 5), (1001, 12), (10001, 25), (100001, 80)):
        a = (sensor_count - translations) // 2
        b = (a - translations) // 2
        c = a - b
        sites = (0, a - c, a - b, a + b, a + c, 2 * a)
        signs = (-1, 1, 1, -1, -1, 1)
        seen = set()
        for start in range(translations):
            shifted = [site + start for site in sites]
            assert len(set(shifted)) == 6 and seen.isdisjoint(shifted)
            assert min(shifted) >= 0 and max(shifted) < sensor_count
            assert signed_moments(zip(shifted, signs), 3) == (0, 0, 0, 6 * a * b * c)
            seen.update(shifted)
        charge = Fraction(6 * a * b * c, (sensor_count - 1) ** 3)
        squared_bias_factors.append((6 / charge) ** 2)

    assert all(
        earlier > later > 1024
        for earlier, later in zip(squared_bias_factors, squared_bias_factors[1:])
    )
    assert squared_bias_factors[-1] < 1029
    values = ", ".join(f"{float(value):.2f}" for value in squared_bias_factors)
    print(f"Six-site cubic moments and packing passed. Squared bias factors: {values}.")


def verify_coarse_phase_lift():
    charge = 13.25
    interval = (-2.0, 2.0)
    cases = 0
    for numerator in range(-40, 41):
        beta = numerator / 20
        for phase_error in (-0.04, 0.0, 0.04):
            fine_angle = phase(exp(1j * (charge * beta + phase_error)))
            for coarse_error in (-0.1, 0.1):
                coarse = beta + coarse_error
                branch = round((charge * coarse - fine_angle) / tau)
                lift = (fine_angle + branch * tau) / charge
                assert isclose(lift, beta + phase_error / charge, abs_tol=1e-14)
                clipped = max(interval[0], min(interval[1], lift))
                assert abs(clipped - beta) <= abs(phase_error / charge) + 1e-14
                cases += 1
    print(f"Nearest coarse phase lift and clipping passed for {cases} deterministic cases.")


def main():
    verify_indistinguishable_fields()
    verify_binary_interpolation()
    verify_six_site_cubic()
    verify_coarse_phase_lift()


if __name__ == "__main__":
    main()
