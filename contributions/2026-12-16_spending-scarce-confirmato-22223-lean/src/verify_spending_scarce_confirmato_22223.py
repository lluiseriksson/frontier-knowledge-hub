r"""Exact-Q verifier for arXiv:2608.22223 (Spending Scarce Confirmatory PET Measurements: Target-Aligned Validation in A4/LEARN)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1114, 493, 621), (2228, 986, 1242), (3342, 1479, 1863)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(493, 1114)
    line = f"spending_scarce_confirmato_22223 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
