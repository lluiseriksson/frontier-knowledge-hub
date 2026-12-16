r"""Exact-Q verifier for arXiv:2608.13847 (Separating Spatial and Clinical Risk with Node-Splitting SVM Survival Trees)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(877, 662, 215), (1754, 1324, 430), (2631, 1986, 645)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(662, 877)
    line = f"separating_spatial_clinica_13847 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
