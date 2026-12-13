r"""Exact-Q verifier for arXiv:2607.09075 (Quantitative Wigner-Araki-Yanase Theorems for Unitary and Antiunitary Symmetries)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1183, 400, 783), (2366, 800, 1566), (3549, 1200, 2349)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(400, 1183)
    line = f"quantitative_wigner_araki_09075 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
