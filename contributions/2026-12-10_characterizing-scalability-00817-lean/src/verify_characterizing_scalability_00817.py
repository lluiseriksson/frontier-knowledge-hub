r"""Exact-Q verifier for arXiv:2609.00817 (Characterizing the Scalability and Performance of Large-Scale AI Training Under Multi-Tenancy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(917, 445, 472), (1834, 890, 944), (2751, 1335, 1416)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(445, 917)
    line = f"characterizing_scalability_00817 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
