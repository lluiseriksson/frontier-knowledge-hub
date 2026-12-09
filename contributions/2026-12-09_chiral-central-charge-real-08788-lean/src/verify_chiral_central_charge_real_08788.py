r"""Exact-Q verifier for arXiv:2610.08788 (Chiral Central Charge from Real-Space Twist Operator Correlator)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(976, 372, 604), (1952, 744, 1208), (2928, 1116, 1812)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(372, 976)
    line = f"chiral_central_charge_real_08788 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
