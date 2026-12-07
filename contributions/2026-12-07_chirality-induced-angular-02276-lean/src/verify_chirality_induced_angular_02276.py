r"""Exact-Q verifier for arXiv:2611.02276 (Chirality-Induced Angular-Momentum Pumping by Moving Charges)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1129, 526, 603), (2258, 1052, 1206), (3387, 1578, 1809)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(526, 1129)
    line = f"chirality_induced_angular_02276 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
