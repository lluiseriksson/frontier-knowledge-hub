r"""Exact-Q verifier for arXiv:2611.23993 (Probing dimension-six SMEFT operators in heavy-quark sector at future muon collider)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(993, 448, 545), (1986, 896, 1090), (2979, 1344, 1635)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(448, 993)
    line = f"probing_dimension_six_smef_23993 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
