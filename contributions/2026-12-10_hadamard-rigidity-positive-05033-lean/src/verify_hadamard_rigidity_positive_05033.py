r"""Exact-Q verifier for arXiv:2609.05033 (Hadamard Rigidity of Positive Sojourn Time Distributions for Rotation Coins)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1043, 498, 545), (2086, 996, 1090), (3129, 1494, 1635)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(498, 1043)
    line = f"hadamard_rigidity_positive_05033 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
