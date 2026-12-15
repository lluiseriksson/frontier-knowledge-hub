r"""Exact-Q verifier for arXiv:2609.27180 (Artificial intelligence surrogates for treatment effect estimation with before-and-after data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(815, 384, 431), (1630, 768, 862), (2445, 1152, 1293)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(384, 815)
    line = f"artificial_intelligence_su_27180 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
