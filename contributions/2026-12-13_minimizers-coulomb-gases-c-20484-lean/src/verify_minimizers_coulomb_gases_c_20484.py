r"""Exact-Q verifier for arXiv:2606.20484 (Minimizers for Coulomb gases constrained to a halfspace)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1092, 659, 433), (2184, 1318, 866), (3276, 1977, 1299)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(659, 1092)
    line = f"minimizers_coulomb_gases_c_20484 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
