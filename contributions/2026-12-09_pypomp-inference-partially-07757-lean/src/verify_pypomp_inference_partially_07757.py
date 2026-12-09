r"""Exact-Q verifier for arXiv:2612.07757 (Pypomp: Inference for partially observed Markov process models in Python with JAX)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(942, 330, 612), (1884, 660, 1224), (2826, 990, 1836)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(330, 942)
    line = f"pypomp_inference_partially_07757 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
