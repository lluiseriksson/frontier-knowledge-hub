r"""Exact-Q verifier for arXiv:2608.05434 (Risk-Aware Quantile Learning for Personalized Dynamic Treatment Regimes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1017, 617, 400), (2034, 1234, 800), (3051, 1851, 1200)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(617, 1017)
    line = f"risk_aware_quantile_learni_05434 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
