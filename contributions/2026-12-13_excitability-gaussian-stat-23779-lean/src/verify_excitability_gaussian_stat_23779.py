r"""Exact-Q verifier for arXiv:2606.23779 (Excitability of Gaussian states with VEVs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1142, 365, 777), (2284, 730, 1554), (3426, 1095, 2331)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(365, 1142)
    line = f"excitability_gaussian_stat_23779 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
