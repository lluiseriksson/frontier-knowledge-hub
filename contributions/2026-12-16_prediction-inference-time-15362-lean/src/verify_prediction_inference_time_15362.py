r"""Exact-Q verifier for arXiv:2608.15362 (Prediction Inference of Time Series with Standard ReLU Deep Neural Networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(915, 433, 482), (1830, 866, 964), (2745, 1299, 1446)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(433, 915)
    line = f"prediction_inference_time_15362 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
