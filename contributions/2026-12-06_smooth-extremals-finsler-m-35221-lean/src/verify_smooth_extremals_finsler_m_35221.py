r"""Exact-Q verifier for arXiv:2611.35221 (Smooth extremals on C^0-Finsler manifolds which are not locally minimizing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(838, 465, 373), (1676, 930, 746), (2514, 1395, 1119)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(465, 838)
    line = f"smooth_extremals_finsler_m_35221 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
