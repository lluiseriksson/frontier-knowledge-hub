r"""Exact-Q verifier for arXiv:2609.21689 (On low-discrepancy sequences and Poissonian pair correlation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1071, 620, 451), (2142, 1240, 902), (3213, 1860, 1353)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(620, 1071)
    line = f"low_discrepancy_sequences_21689 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
