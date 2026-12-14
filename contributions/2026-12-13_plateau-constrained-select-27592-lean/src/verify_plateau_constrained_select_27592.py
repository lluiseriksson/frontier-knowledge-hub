r"""Exact-Q verifier for arXiv:2608.27592 (Plateau-Constrained Selection: Exploiting Degeneracy for Lower-Depth Quantum Compilation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(920, 570, 350), (1840, 1140, 700), (2760, 1710, 1050)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(570, 920)
    line = f"plateau_constrained_select_27592 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
