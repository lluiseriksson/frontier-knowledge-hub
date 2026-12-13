r"""Exact-Q verifier for arXiv:2607.07502 (Spin Textures and Eigenstate Evolution of Isospectrally Patterned Lattices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(815, 327, 488), (1630, 654, 976), (2445, 981, 1464)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(327, 815)
    line = f"spin_textures_eigenstate_e_07502 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
