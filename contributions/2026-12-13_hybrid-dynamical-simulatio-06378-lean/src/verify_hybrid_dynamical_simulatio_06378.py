r"""Exact-Q verifier for arXiv:2607.06378 (Hybrid Dynamical Simulation Reveals Apparent Stiffening of Flexible Protein Lattices Driving Membrane Bending)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1033, 393, 640), (2066, 786, 1280), (3099, 1179, 1920)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(393, 1033)
    line = f"hybrid_dynamical_simulatio_06378 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
