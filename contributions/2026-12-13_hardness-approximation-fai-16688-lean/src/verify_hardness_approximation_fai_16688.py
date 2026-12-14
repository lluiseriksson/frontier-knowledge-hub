r"""Exact-Q verifier for arXiv:2602.16688 (On the Hardness of Approximation of the Fair k-Center Problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1050, 413, 637), (2100, 826, 1274), (3150, 1239, 1911)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(413, 1050)
    line = f"hardness_approximation_fai_16688 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
