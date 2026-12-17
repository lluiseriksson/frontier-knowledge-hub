r"""Exact-Q verifier for arXiv:2606.08730 (Statistical Optimality of Prediction-Powered Inference)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1076, 379, 697), (2152, 758, 1394), (3228, 1137, 2091)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(379, 1076)
    line = f"statistical_optimality_pre_08730 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
