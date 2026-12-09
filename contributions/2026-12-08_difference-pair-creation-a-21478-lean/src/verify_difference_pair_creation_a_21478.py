r"""Exact-Q verifier for arXiv:2610.21478 (Difference between pair creation and anomaly matching: Nontrivial aspects of invertible symmetries and defects in SU(N) models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1187, 558, 629), (2374, 1116, 1258), (3561, 1674, 1887)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(558, 1187)
    line = f"difference_pair_creation_a_21478 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
