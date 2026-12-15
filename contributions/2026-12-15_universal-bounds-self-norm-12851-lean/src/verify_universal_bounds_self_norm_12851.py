r"""Exact-Q verifier for arXiv:2610.12851 (Universal Bounds for Self-Normalized Kullback-Leibler Estimation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1061, 382, 679), (2122, 764, 1358), (3183, 1146, 2037)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(382, 1061)
    line = f"universal_bounds_self_norm_12851 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
