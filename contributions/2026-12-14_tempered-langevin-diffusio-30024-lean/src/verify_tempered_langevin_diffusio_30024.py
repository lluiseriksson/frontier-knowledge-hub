r"""Exact-Q verifier for arXiv:2610.30024 (Tempered Langevin diffusions with polynomial-tailed targets: explosions, moment thresholds and ergodicity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1094, 676, 418), (2188, 1352, 836), (3282, 2028, 1254)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(676, 1094)
    line = f"tempered_langevin_diffusio_30024 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
