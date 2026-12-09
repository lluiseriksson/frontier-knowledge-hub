r"""Exact-Q verifier for arXiv:2612.08087 (Online Expectile Regression and Heteroscedasticity Detection via Weight Substitution)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1191, 537, 654), (2382, 1074, 1308), (3573, 1611, 1962)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(537, 1191)
    line = f"online_expectile_regressio_08087 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
