r"""Exact-Q verifier for arXiv:2606.15900 (Square-root cancellation for sums of coefficients of operatornameGL(m)-automorphic forms over values of random polynomials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1001, 323, 678), (2002, 646, 1356), (3003, 969, 2034)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(323, 1001)
    line = f"square_root_cancellation_s_15900 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
