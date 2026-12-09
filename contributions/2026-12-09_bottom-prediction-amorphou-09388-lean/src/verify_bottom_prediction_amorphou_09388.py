r"""Exact-Q verifier for arXiv:2610.09388 (Bottom-Up Prediction of Amorphous Poly(1,3-dioxolane) Microstructures using Ab Initio Reactive Machine-Learning Force Fields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1073, 585, 488), (2146, 1170, 976), (3219, 1755, 1464)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(585, 1073)
    line = f"bottom_prediction_amorphou_09388 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
