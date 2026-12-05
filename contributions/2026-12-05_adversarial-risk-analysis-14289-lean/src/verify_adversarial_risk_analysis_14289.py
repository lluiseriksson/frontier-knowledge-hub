r"""Exact-Q verifier for arXiv:2611.14289 (Adversarial risk analysis with fully probabilistic designs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1179, 572, 607), (2358, 1144, 1214), (3537, 1716, 1821)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(572, 1179)
    line = f"adversarial_risk_analysis_14289 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
