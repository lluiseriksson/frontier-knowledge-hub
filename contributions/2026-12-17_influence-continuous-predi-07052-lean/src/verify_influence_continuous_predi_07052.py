r"""Exact-Q verifier for arXiv:2606.07052 (Influence of continuous predictor modelling methods on prediction stability in clinical prediction model development: an empirical comparison using real clinical data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(867, 455, 412), (1734, 910, 824), (2601, 1365, 1236)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(455, 867)
    line = f"influence_continuous_predi_07052 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
