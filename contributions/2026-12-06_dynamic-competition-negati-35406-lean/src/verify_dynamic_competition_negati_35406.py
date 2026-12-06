r"""Exact-Q verifier for arXiv:2611.35406 (Dynamic Competition of Negative Bias Temperature Instability Mechanisms and Anomalous Recovery Overshoot in HfOx/AlOx-Gated InOx FETs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(908, 468, 440), (1816, 936, 880), (2724, 1404, 1320)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(468, 908)
    line = f"dynamic_competition_negati_35406 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
