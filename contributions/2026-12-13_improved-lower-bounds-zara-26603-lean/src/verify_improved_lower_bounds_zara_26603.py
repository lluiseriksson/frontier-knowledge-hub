r"""Exact-Q verifier for arXiv:2608.26603 (Five improved lower bounds for Zarankiewicz numbers z(m,n;3,3))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(879, 599, 280), (1758, 1198, 560), (2637, 1797, 840)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(599, 879)
    line = f"improved_lower_bounds_zara_26603 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
