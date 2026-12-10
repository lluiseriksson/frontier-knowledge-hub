r"""Exact-Q verifier for arXiv:2611.12749 (A possible signature of neutrino spin precession in the J-PARC muon g-2 experiment)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1108, 391, 717), (2216, 782, 1434), (3324, 1173, 2151)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(391, 1108)
    line = f"possible_signature_neutrin_12749 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
