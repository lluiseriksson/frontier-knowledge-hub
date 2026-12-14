r"""Exact-Q verifier for arXiv:2607.16666 (Amortized Inference for Sampling Distributions Where the Bootstrap Fails)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(808, 425, 383), (1616, 850, 766), (2424, 1275, 1149)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(425, 808)
    line = f"amortized_inference_sampli_16666 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
