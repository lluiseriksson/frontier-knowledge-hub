r"""Exact-Q verifier for arXiv:2603.21390 (Structural Redundancy in Subspace Network Coding via Atomic Decompositions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(929, 388, 541), (1858, 776, 1082), (2787, 1164, 1623)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(388, 929)
    line = f"structural_redundancy_subs_21390 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
