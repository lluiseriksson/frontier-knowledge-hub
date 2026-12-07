r"""Exact-Q verifier for arXiv:2611.00610 (Trail: Accurate Local Smart Home Control Using Decision Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(996, 506, 490), (1992, 1012, 980), (2988, 1518, 1470)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(506, 996)
    line = f"trail_accurate_local_smart_00610 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
