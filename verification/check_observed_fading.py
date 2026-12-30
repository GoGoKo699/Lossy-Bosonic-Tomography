"""Check matched score weights and numerically integrate a fading law."""

from math import exp, fsum, log, sqrt


# Equal probability of transmissions 1 and 1/2.
x = 10
attenuation = [1.0, exp(-x/2)]
response = sum(a*a for a in attenuation) / 2
matched = [a / response for a in attenuation]
separate = [1/a for a in attenuation]
for weights in (matched, separate):
    assert abs(sum(a*w for a, w in zip(attenuation, weights)) / 2 - 1) < 1e-12
best = sum(w*w for w in matched) / 2
other = sum(w*w for w in separate) / 2
assert abs(best - 1/response) < 1e-12 and other > 1000 * best


def transformed_cost(x):
    # For p=lambda=1, T=1/(1+Y) with Y exponential of mean one.
    # Subtract the minimal exponent to keep the integrand representable.
    center = 2 * sqrt(x) - 1
    step = 0.05
    grid = ((j + 0.5) * step for j in range(int(5 * sqrt(x) / step)))
    area = step * fsum(exp(center - y - x / (1 + y)) for y in grid)
    return center - log(area)


ratios = [transformed_cost(r*r) / r for r in (10, 100, 1000)]
assert ratios[0] < ratios[1] < ratios[2] < 2
assert ratios[-1] > 1.99
print(f"Second moments {best:.5f} and {other:.3f}, exponent ratios {ratios}. OK")
