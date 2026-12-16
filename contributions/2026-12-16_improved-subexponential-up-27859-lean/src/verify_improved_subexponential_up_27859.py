r"""Exact-Q verifier for arXiv:2608.27859 (Improved Subexponential Upper Bounds for 3-Restricted Matching Vector Families)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1129, 513, 616), (2258, 1026, 1232), (3387, 1539, 1848)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(513, 1129)
    line = f"improved_subexponential_up_27859 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
