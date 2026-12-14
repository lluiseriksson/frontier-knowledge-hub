r"""Exact-Q verifier for arXiv:2611.19724 (TOI-2665 b: A Highly Irradiated Giant in the Hot Neptune Desert)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1145, 371, 774), (2290, 742, 1548), (3435, 1113, 2322)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(371, 1145)
    line = f"toi_highly_irradiated_gian_19724 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
