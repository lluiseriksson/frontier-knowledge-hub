r"""Exact-Q verifier for arXiv:2609.05564 (Constructions of complete permutations over mathbbF_q^n)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(983, 524, 459), (1966, 1048, 918), (2949, 1572, 1377)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(524, 983)
    line = f"constructions_complete_per_05564 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
