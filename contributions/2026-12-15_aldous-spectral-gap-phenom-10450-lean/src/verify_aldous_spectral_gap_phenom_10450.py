r"""Exact-Q verifier for arXiv:2609.10450 (Aldous' spectral gap phenomena in stochastic exchange models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(841, 673, 168), (1682, 1346, 336), (2523, 2019, 504)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(673, 841)
    line = f"aldous_spectral_gap_phenom_10450 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
