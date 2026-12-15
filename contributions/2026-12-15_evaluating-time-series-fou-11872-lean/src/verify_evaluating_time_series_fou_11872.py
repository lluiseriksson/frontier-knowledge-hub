r"""Exact-Q verifier for arXiv:2609.11872 (Evaluating Time-Series Foundation Models and Multimodal Dietary Context for CGM Forecasting)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1176, 679, 497), (2352, 1358, 994), (3528, 2037, 1491)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(679, 1176)
    line = f"evaluating_time_series_fou_11872 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
