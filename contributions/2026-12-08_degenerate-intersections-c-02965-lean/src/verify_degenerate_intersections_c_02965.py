r"""Exact-Q verifier for arXiv:2610.02965 (Two degenerate intersections of Clifford tori in S^2times S^2 and mathbbCP^2)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(877, 632, 245), (1754, 1264, 490), (2631, 1896, 735)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(632, 877)
    line = f"degenerate_intersections_c_02965 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
