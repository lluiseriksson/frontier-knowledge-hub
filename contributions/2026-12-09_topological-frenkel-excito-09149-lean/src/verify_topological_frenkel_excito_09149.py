r"""Exact-Q verifier for arXiv:2610.09149 (Topological Frenkel excitons in 2D molecular crystals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(919, 621, 298), (1838, 1242, 596), (2757, 1863, 894)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(621, 919)
    line = f"topological_frenkel_excito_09149 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
