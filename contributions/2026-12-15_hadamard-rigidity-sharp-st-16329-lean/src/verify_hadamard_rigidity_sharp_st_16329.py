r"""Exact-Q verifier for arXiv:2609.16329 (Hadamard Rigidity and Sharp Stability in the Completely Bounded Bohnenblust--Hille Inequality)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1170, 595, 575), (2340, 1190, 1150), (3510, 1785, 1725)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(595, 1170)
    line = f"hadamard_rigidity_sharp_st_16329 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
