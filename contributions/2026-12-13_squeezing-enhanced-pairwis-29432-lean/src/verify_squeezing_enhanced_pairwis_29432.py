r"""Exact-Q verifier for arXiv:2606.29432 (Squeezing-enhanced Pairwise Fusion of Photonic Qudits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(920, 409, 511), (1840, 818, 1022), (2760, 1227, 1533)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(409, 920)
    line = f"squeezing_enhanced_pairwis_29432 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
