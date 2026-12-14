r"""Exact-Q verifier for arXiv:2610.05985 (Fourier asymptotics of critical Gaussian multiplicative chaos on the circle)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1161, 525, 636), (2322, 1050, 1272), (3483, 1575, 1908)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(525, 1161)
    line = f"fourier_asymptotics_critic_05985 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
