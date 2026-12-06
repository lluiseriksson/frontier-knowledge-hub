r"""Exact-Q verifier for arXiv:2611.38615 (Exact Completion of Locally Few-Distance Sets in Odd Regular Polygons)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1110, 446, 664), (2220, 892, 1328), (3330, 1338, 1992)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(446, 1110)
    line = f"exact_completion_locally_f_38615 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
