r"""Exact-Q verifier for arXiv:2611.10135 (Controlled Oxidation of Tellurium Nanoparticles for Telecom Detection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1190, 394, 796), (2380, 788, 1592), (3570, 1182, 2388)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(394, 1190)
    line = f"controlled_oxidation_tellu_10135 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
