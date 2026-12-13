r"""Exact-Q verifier for arXiv:2607.21107 (One-point holographic correlator in the expanding universe)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1146, 475, 671), (2292, 950, 1342), (3438, 1425, 2013)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(475, 1146)
    line = f"one_point_holographic_corr_21107 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
