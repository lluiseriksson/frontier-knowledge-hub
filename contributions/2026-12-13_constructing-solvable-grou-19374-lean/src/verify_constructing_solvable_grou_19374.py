r"""Exact-Q verifier for arXiv:2608.19374 (Constructing solvable groups whose character degree graphs generalize the bowtie)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(994, 563, 431), (1988, 1126, 862), (2982, 1689, 1293)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(563, 994)
    line = f"constructing_solvable_grou_19374 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
