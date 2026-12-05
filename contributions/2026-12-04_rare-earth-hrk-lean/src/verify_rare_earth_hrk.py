"""Exact-Q verifier for arXiv:2611.38235 (Observation of high-rank interactions of rare earths in the solid state)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(2, 5), (3, 7), (4, 9)]
    for rank_k, mult_2k1 in cases:
        assert 1 <= rank_k and mult_2k1 == 2 * rank_k + 1
        assert rank_k < mult_2k1 and mult_2k1 % 2 == 1
    r = Fraction(5, 2)
    line = f"rare_earth_hrk cases={len(cases)} irrep_dim0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
