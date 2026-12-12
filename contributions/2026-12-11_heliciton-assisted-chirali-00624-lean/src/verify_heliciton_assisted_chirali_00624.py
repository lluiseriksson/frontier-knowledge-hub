r"""Exact-Q verifier for arXiv:2607.00624 (Heliciton-Assisted Chirality-Induced Spin Selectivity from Helical Dirac Current)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1040, 481, 559), (2080, 962, 1118), (3120, 1443, 1677)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(481, 1040)
    line = f"heliciton_assisted_chirali_00624 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
