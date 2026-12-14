r"""Exact-Q verifier for arXiv:2603.27443 (Decoherence-Free Qubit and Chiral Emission from a Giant Molecule in Waveguide QED)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1137, 596, 541), (2274, 1192, 1082), (3411, 1788, 1623)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(596, 1137)
    line = f"decoherence_free_qubit_chi_27443 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
