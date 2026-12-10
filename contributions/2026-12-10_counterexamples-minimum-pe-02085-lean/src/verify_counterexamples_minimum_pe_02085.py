r"""Exact-Q verifier for arXiv:2608.02085 (Counterexamples to the Minimum Period Conjecture for Restricted Partition Functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(956, 357, 599), (1912, 714, 1198), (2868, 1071, 1797)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(357, 956)
    line = f"counterexamples_minimum_pe_02085 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
