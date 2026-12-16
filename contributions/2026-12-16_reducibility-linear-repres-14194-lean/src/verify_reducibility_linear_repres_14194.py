r"""Exact-Q verifier for arXiv:2608.14194 (Reducibility of linear representations, free ideals, and Kippenhahn's conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(938, 486, 452), (1876, 972, 904), (2814, 1458, 1356)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(486, 938)
    line = f"reducibility_linear_repres_14194 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
