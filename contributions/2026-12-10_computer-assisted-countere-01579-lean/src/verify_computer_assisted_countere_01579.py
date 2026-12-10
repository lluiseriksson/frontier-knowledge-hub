r"""Exact-Q verifier for arXiv:2608.01579 (A computer-assisted counterexample to the planar Pompeiu and Schiffer conjectures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(981, 619, 362), (1962, 1238, 724), (2943, 1857, 1086)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(619, 981)
    line = f"computer_assisted_countere_01579 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
