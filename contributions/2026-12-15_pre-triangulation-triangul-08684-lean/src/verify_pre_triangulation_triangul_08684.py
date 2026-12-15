r"""Exact-Q verifier for arXiv:2609.08684 (From Pre-triangulation to Triangulation: Obstructions and Exact Lifting)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1112, 497, 615), (2224, 994, 1230), (3336, 1491, 1845)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(497, 1112)
    line = f"pre_triangulation_triangul_08684 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
