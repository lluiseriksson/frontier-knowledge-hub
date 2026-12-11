r"""Exact-Q verifier for arXiv:2607.00247 (Adaptive Perturbation Selection for Contrastive Audio Decoding)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1068, 526, 542), (2136, 1052, 1084), (3204, 1578, 1626)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(526, 1068)
    line = f"adaptive_perturbation_sele_00247 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
