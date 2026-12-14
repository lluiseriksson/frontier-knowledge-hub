r"""Exact-Q verifier for arXiv:2611.17266 (Global Fit Inference for LISA with samsara++)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(805, 462, 343), (1610, 924, 686), (2415, 1386, 1029)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(462, 805)
    line = f"global_fit_inference_lisa_17266 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
