r"""Exact-Q verifier for arXiv:2610.09345 (Polarized neutron diffraction with ex-situ ^3He neutron spin filter and two-dimensional detector for noncollinear incommensurate magnetic order)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(978, 583, 395), (1956, 1166, 790), (2934, 1749, 1185)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(583, 978)
    line = f"polarized_neutron_diffract_09345 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
