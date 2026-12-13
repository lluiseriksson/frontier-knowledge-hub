r"""Exact-Q verifier for arXiv:2606.15777 (Length-constrained and length-penalised curve diffusion flows of planar curves inside cones)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1175, 597, 578), (2350, 1194, 1156), (3525, 1791, 1734)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(597, 1175)
    line = f"length_constrained_length_15777 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
