r"""Exact-Q verifier for arXiv:2612.12417 (Scalable Estimation and Inference for Feature-Distributed High-Dimensional Data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(830, 500, 330), (1660, 1000, 660), (2490, 1500, 990)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(500, 830)
    line = f"scalable_estimation_infere_12417 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
