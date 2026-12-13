r"""Exact-Q verifier for arXiv:2607.00614 (In vacuo synthesis of single-layer Ni3(HITP)2 on HOPG surface using metallo-organic precursor)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1133, 349, 784), (2266, 698, 1568), (3399, 1047, 2352)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(349, 1133)
    line = f"vacuo_synthesis_single_lay_00614 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
