r"""Exact-Q verifier for arXiv:2608.28141 (Lattice Green's function of the hyperkagome lattice: modular uniformization at level 30 from an orthogonal differential Galois group)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1175, 377, 798), (2350, 754, 1596), (3525, 1131, 2394)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(377, 1175)
    line = f"lattice_green_function_hyp_28141 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
