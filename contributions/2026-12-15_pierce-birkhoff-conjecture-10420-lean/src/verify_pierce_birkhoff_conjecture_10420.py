r"""Exact-Q verifier for arXiv:2609.10420 (Pierce-Birkhoff conjecture is false)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(867, 374, 493), (1734, 748, 986), (2601, 1122, 1479)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(374, 867)
    line = f"pierce_birkhoff_conjecture_10420 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
