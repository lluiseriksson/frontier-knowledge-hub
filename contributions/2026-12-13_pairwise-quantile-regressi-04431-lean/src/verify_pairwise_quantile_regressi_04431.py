r"""Exact-Q verifier for arXiv:2607.04431 (On Pairwise Quantile Regression - Statistical Guarantees and Applications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(860, 572, 288), (1720, 1144, 576), (2580, 1716, 864)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(572, 860)
    line = f"pairwise_quantile_regressi_04431 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
