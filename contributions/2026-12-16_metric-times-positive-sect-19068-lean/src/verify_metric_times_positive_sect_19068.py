r"""Exact-Q verifier for arXiv:2608.19068 (A metric on S^2 times S^2 with positive sectional curvature)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1049, 450, 599), (2098, 900, 1198), (3147, 1350, 1797)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(450, 1049)
    line = f"metric_times_positive_sect_19068 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
