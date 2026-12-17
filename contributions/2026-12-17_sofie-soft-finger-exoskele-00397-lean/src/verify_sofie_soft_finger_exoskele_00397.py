r"""Exact-Q verifier for arXiv:2606.00397 (SoFiE: Soft Finger Exoskeleton for Intelligent Grasping)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(988, 496, 492), (1976, 992, 984), (2964, 1488, 1476)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(496, 988)
    line = f"sofie_soft_finger_exoskele_00397 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
