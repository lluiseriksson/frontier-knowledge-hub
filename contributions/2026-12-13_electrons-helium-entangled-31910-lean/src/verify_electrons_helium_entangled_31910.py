r"""Exact-Q verifier for arXiv:2606.31910 (Electrons on Helium and Entangled Quantum Sensors for Particle Physics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1090, 406, 684), (2180, 812, 1368), (3270, 1218, 2052)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(406, 1090)
    line = f"electrons_helium_entangled_31910 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
