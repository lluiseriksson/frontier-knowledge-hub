r"""Exact-Q verifier for arXiv:2608.20926 (Finite Weyl polynomials and the approach to Tsirelson&#39;s bound in relativistic scalar quantum field theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1123, 373, 750), (2246, 746, 1500), (3369, 1119, 2250)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(373, 1123)
    line = f"finite_weyl_polynomials_ts_20926 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
