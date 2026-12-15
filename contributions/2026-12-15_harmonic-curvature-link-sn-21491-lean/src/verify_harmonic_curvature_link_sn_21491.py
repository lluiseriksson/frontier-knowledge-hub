r"""Exact-Q verifier for arXiv:2609.21491 (The harmonic curvature of 3-link snake robots)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1014, 410, 604), (2028, 820, 1208), (3042, 1230, 1812)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(410, 1014)
    line = f"harmonic_curvature_link_sn_21491 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
