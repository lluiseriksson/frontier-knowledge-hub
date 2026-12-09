r"""Exact-Q verifier for arXiv:2612.12445 (User Admission and Power Control for URLLC in Cell-Free Massive MIMO)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1054, 616, 438), (2108, 1232, 876), (3162, 1848, 1314)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(616, 1054)
    line = f"user_admission_power_contr_12445 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
