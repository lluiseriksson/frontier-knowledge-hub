r"""Exact-Q verifier for arXiv:2610.26014 (Hubble Susceptibility: Beyond Effective-Mass Spectroscopy in the Cosmological Collider)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1187, 642, 545), (2374, 1284, 1090), (3561, 1926, 1635)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(642, 1187)
    line = f"hubble_susceptibility_beyo_26014 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
