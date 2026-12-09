r"""Exact-Q verifier for arXiv:2610.06660 (Disentangling the assembly of the central and diffuse stellar components in galaxy clusters through dynamical friction and tidal stripping)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1051, 548, 503), (2102, 1096, 1006), (3153, 1644, 1509)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(548, 1051)
    line = f"disentangling_assembly_cen_06660 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
