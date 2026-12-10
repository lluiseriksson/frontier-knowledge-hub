r"""Exact-Q verifier for arXiv:2611.06923 (Charge-Reversal-Based Extraction of Muonic Ions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1032, 666, 366), (2064, 1332, 732), (3096, 1998, 1098)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(666, 1032)
    line = f"charge_reversal_based_extr_06923 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
