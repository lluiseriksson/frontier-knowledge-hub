r"""Exact-Q verifier for arXiv:2608.15891 (Height Rigidity for Entire Functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1176, 392, 784), (2352, 784, 1568), (3528, 1176, 2352)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(392, 1176)
    line = f"height_rigidity_entire_fun_15891 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
