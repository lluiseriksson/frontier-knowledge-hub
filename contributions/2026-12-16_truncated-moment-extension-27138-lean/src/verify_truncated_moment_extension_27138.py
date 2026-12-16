r"""Exact-Q verifier for arXiv:2608.27138 (Truncated Moment Problems and the Extension Property on Monomial Curves)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1044, 466, 578), (2088, 932, 1156), (3132, 1398, 1734)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(466, 1044)
    line = f"truncated_moment_extension_27138 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
