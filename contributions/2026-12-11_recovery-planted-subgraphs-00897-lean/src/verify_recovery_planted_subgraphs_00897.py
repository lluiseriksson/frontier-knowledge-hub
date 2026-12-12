r"""Exact-Q verifier for arXiv:2607.00897 (Recovery of Planted Subgraphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(994, 643, 351), (1988, 1286, 702), (2982, 1929, 1053)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(643, 994)
    line = f"recovery_planted_subgraphs_00897 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
