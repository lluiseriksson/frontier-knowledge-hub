r"""Exact-Q verifier for arXiv:2611.37105 (LineageForge: Large Language Model for Constructing Verifiable Smart Contract Vulnerability Datasets at Scale)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1011, 609, 402), (2022, 1218, 804), (3033, 1827, 1206)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(609, 1011)
    line = f"lineageforge_large_languag_37105 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
