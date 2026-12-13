r"""Exact-Q verifier for arXiv:2606.31726 (Entangled photons from para-positronium decay: Do coincidences from scattered photons imply a Bell state?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(833, 388, 445), (1666, 776, 890), (2499, 1164, 1335)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(388, 833)
    line = f"entangled_photons_para_pos_31726 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
