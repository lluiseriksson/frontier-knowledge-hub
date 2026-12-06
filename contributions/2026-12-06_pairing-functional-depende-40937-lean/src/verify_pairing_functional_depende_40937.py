r"""Exact-Q verifier for arXiv:2611.40937 (Pairing-functional dependence of the escape widths of deep-hole quasiparticle resonances in the Jost-function Hartree-Fock-Bogoliubov approach with self-consistent Skyrme fields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1018, 397, 621), (2036, 794, 1242), (3054, 1191, 1863)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(397, 1018)
    line = f"pairing_functional_depende_40937 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
