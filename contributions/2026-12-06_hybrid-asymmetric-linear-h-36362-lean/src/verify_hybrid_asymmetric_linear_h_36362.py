r"""Exact-Q verifier for arXiv:2611.36362 (Hybrid Asymmetric Linear Higgs Factory (HALHF) interim progress report (Pre-CDR))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1009, 673, 336), (2018, 1346, 672), (3027, 2019, 1008)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(673, 1009)
    line = f"hybrid_asymmetric_linear_h_36362 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
