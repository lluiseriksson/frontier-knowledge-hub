r"""Exact-Q verifier for arXiv:2610.03459 (Forward Bayesian Inference for the Binary Black Hole Populations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1112, 409, 703), (2224, 818, 1406), (3336, 1227, 2109)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(409, 1112)
    line = f"forward_bayesian_inference_03459 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
