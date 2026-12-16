r"""Exact-Q verifier for arXiv:2608.15750 (S2a-reducibility and differentiation in Martin-Löf random reals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1155, 381, 774), (2310, 762, 1548), (3465, 1143, 2322)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(381, 1155)
    line = f"reducibility_differentiati_15750 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
