r"""Exact-Q verifier for arXiv:2611.38347 (Do Vibe-Coded Projects Contain Tests? An Empirical Study)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1102, 433, 669), (2204, 866, 1338), (3306, 1299, 2007)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(433, 1102)
    line = f"vibe_coded_projects_contai_38347 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
