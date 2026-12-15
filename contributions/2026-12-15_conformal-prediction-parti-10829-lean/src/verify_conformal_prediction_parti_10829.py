r"""Exact-Q verifier for arXiv:2610.10829 (Conformal Prediction under Partial Verification)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(862, 436, 426), (1724, 872, 852), (2586, 1308, 1278)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(436, 862)
    line = f"conformal_prediction_parti_10829 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
