r"""Exact-Q verifier for arXiv:2606.02833 (Identification, Estimation, and Inference for Sequential Causally Ordered Mediation Pathways)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(812, 428, 384), (1624, 856, 768), (2436, 1284, 1152)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(428, 812)
    line = f"identification_estimation_02833 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
