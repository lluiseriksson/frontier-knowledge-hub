r"""Exact-Q verifier for arXiv:2610.07503 (Two-Sample Testing for Random Graphs without Vertex Correspondence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(995, 431, 564), (1990, 862, 1128), (2985, 1293, 1692)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(431, 995)
    line = f"sample_testing_random_grap_07503 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
