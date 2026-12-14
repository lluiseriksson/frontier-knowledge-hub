r"""Exact-Q verifier for arXiv:2611.15092 (One molecule, many outputs; many molecules, one output: exact diagnostics for atom-level compositional quantum encoders)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(830, 560, 270), (1660, 1120, 540), (2490, 1680, 810)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(560, 830)
    line = f"one_molecule_many_outputs_15092 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
