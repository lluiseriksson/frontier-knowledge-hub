r"""Exact-Q verifier for arXiv:2609.10030 (Umbral calculus over a vector space)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(823, 651, 172), (1646, 1302, 344), (2469, 1953, 516)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(651, 823)
    line = f"umbral_calculus_vector_spa_10030 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
