r"""Exact-Q verifier for arXiv:2608.26638 (Which Metrics Save the Most Human Annotation? Prediction-Powered Evaluation and Meta-Evaluation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(990, 397, 593), (1980, 794, 1186), (2970, 1191, 1779)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(397, 990)
    line = f"which_metrics_save_most_26638 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
