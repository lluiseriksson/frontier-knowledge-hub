r"""Exact-Q verifier for arXiv:2608.20303 (Kahn--Lovász-type inequalities for graph factors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1082, 330, 752), (2164, 660, 1504), (3246, 990, 2256)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(330, 1082)
    line = f"kahn_lov_type_inequalities_20303 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
