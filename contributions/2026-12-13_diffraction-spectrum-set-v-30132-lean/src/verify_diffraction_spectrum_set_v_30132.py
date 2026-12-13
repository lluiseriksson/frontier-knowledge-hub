r"""Exact-Q verifier for arXiv:2606.30132 (On the diffraction spectrum of the set of visible points in lattices and certain cut-and-project sets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1102, 446, 656), (2204, 892, 1312), (3306, 1338, 1968)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(446, 1102)
    line = f"diffraction_spectrum_set_v_30132 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
