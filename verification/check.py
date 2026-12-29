"""Finite tests of the optical normalizations. No third party dependencies."""
from math import comb, exp, factorial, lgamma, log, pi, sqrt
from cmath import exp as phase


def require(test):
    if not test:
        raise ArithmeticError("failed consistency check")


def element(k, j, z):
    # <k|D(z)|j>, summing by the number of unaffected photons
    return exp(-abs(z)**2/2) * sqrt(factorial(k)*factorial(j)) * sum(
        z**(k-l)*(-z.conjugate())**(j-l)
        / (factorial(k-l)*factorial(j-l)*factorial(l))
        for l in range(min(k, j)+1))


def inversion():
    # Characteristic of a phase-sensitive superposition after binomial loss.
    eta = 0.5
    psi = [sqrt(.8), 0, 1j*sqrt(.2)]
    rho = [[x*y.conjugate() for y in psi] for x in psi]
    out = [[sum(rho[j+l][k+l]*sqrt(comb(j+l,l)*comb(k+l,l))
                * eta**((j+k)/2)*(1-eta)**l for l in range(3-max(j,k)))
            for k in range(3)] for j in range(3)]
    def chi(z):
        return sum(out[j][k]*element(k,j,z) for j in range(3) for k in range(3))
    target = rho[2][0]
    for heterodyne in (False, True):
        a = (1+int(heterodyne)-eta)/eta
        def integrand(t):
            v = 0j
            for m in range(8):
                z = sqrt(t)*phase(2j*pi*m/8)
                w = z/sqrt(eta)
                data = chi(w)*exp(-int(heterodyne)*abs(w)**2/2)
                v += data*exp(a*t/2)*element(0,2,z).conjugate()
            return v/8
        dt = .025
        v = dt/3 * sum((1 if i in (0,1600) else 4 if i%2 else 2)
                       * integrand(i*dt) for i in range(1601))
        require(abs(v-target) < 1e-8)
        print("heterodyne" if heterodyne else "homodyne", "entry error", f"{abs(v-target):.2g}")
    for j in range(9):
        for k in range(5):
            for t in (11, 17, 23):
                bound = exp(k*j/t - t/2 + ((k+j)*log(t)-lgamma(k+1)-lgamma(j+1))/2)
                require(abs(element(k,j,sqrt(t))) <= bound*(1+1e-12))


def packet():
    # Ground state times a compact smooth bump. Log derivative is analytic.
    B, c, eps = 6, .2, .04
    dx = .002
    norm = energy = 0.
    for i in range(-2999,3000):
        x = i*dx
        y = 1-(x/B)**2
        mass = dx*exp(-x*x+2-2/y)
        norm += mass
        energy += mass*((x+2*x/(B**2*y*y))**2+x*x-1)/2
    E0 = energy/norm
    h, L, s = (1+c/4)*eps, (1-c)/eps**2, eps**3
    require(0 < E0 < c/4 and sqrt(2*L) > 2*B)
    require(E0+h*h*L+s < 1)  # background mean below one
    require(2*(1-s)*h*sqrt(1-h*h) > 2*eps)
    print("packet energy", round(E0,7), "support gap", round(sqrt(2*L)-2*B,4))


def mask():
    lowest = float("inf")
    for eta in (.2,.5,.8,1.):
        for k in range(16):
            p = eta**(k+1)
            total = mean = value = 0.
            for j in range(k,600):
                total += p
                mean += p*(j+1)
                value += p/(eta*(j+1)**4)
                p *= (1-eta)*(j+1)/(j+1-k)
            require(abs(total-1) < 1e-12 and abs(mean-(k+1)/eta) < 1e-10)
            lowest = min(lowest,value*(k+1)**4/eta**3)
    require(lowest >= 1-1e-12)
    # Noncommuting density matrices in the eigenbasis of the denominator.
    from itertools import product
    for count in (1,2,3,4):
        x = [[.55,.12j],[-.12j,.45]]
        y = [.75,.25]
        exact = sum(abs(x[j][k])**2/y[k] for j,k in product(range(2), repeat=2))
        total = 0
        for u in product(range(2), repeat=2*count):
            val, den = 1.,1.
            for j,k in zip(u[::2],u[1::2]):
                val *= x[j][k]
                den *= y[k]
            total += abs(val)**2/den
        require(abs(total-exact**count) < 1e-12)
    print("smallest background ratio", round(lowest,9), "product tests passed")


if __name__ == "__main__":
    inversion()
    packet()
    mask()
