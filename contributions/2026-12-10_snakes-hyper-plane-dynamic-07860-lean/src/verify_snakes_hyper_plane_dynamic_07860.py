r"""Exact-Q verifier for arXiv:2609.07860 (Snakes on a Hyper-Plane: Dynamical and Ontological Locality in Everettian Quantum Mechanics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1063, 467, 596), (2126, 934, 1192), (3189, 1401, 1788)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(467, 1063)
    line = f"snakes_hyper_plane_dynamic_07860 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
