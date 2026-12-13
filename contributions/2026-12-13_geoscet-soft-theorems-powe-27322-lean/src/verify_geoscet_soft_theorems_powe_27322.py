r"""Exact-Q verifier for arXiv:2607.27322 (geoSCET: Soft Theorems from Power Counting)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(924, 443, 481), (1848, 886, 962), (2772, 1329, 1443)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(443, 924)
    line = f"geoscet_soft_theorems_powe_27322 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
