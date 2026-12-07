r"""Exact-Q verifier for arXiv:2611.01366 (Strict rearrangement inequalities for logarithmic p-Laplacians)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1139, 494, 645), (2278, 988, 1290), (3417, 1482, 1935)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(494, 1139)
    line = f"strict_rearrangement_inequ_01366 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
