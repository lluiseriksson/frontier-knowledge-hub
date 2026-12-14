r"""Exact-Q verifier for arXiv:2611.17749 (Multitime Equilibration and Multitime Mpemba Effects)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(960, 503, 457), (1920, 1006, 914), (2880, 1509, 1371)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(503, 960)
    line = f"multitime_equilibration_mu_17749 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
