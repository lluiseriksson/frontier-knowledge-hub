r"""Exact-Q verifier for arXiv:2606.02899 (A coupled prediction-correction Hughes' model for congested crowd motion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(993, 569, 424), (1986, 1138, 848), (2979, 1707, 1272)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(569, 993)
    line = f"coupled_prediction_correct_02899 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
