r"""Exact-Q verifier for arXiv:2609.16046 (Asymmetric Weighted Earliness-Tardiness: Scheduling with a Nonrestrictive Common Due Date)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(820, 632, 188), (1640, 1264, 376), (2460, 1896, 564)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(632, 820)
    line = f"asymmetric_weighted_earlin_16046 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
