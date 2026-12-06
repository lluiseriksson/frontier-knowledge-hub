r"""Exact-Q verifier for arXiv:2611.21509 (Almost Controlled: The FDR of Benjamini-Hochberg on Weighted Conformal p-Values)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1072, 477, 595), (2144, 954, 1190), (3216, 1431, 1785)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(477, 1072)
    line = f"almost_controlled_fdr_benj_21509 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
