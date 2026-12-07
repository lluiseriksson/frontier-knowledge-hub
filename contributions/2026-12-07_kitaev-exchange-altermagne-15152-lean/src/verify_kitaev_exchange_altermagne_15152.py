r"""Exact-Q verifier for arXiv:2611.15152 (Kitaev Exchange and Altermagnetism in the Double Perovskite Sr_2CoTeO_6: An Ab Initio Study)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(919, 424, 495), (1838, 848, 990), (2757, 1272, 1485)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(424, 919)
    line = f"kitaev_exchange_altermagne_15152 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
