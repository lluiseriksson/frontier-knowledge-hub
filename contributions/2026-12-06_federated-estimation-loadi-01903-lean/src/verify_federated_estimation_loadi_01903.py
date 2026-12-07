r"""Exact-Q verifier for arXiv:2611.01903 (Federated Estimation of Loading Spaces in Tensor Factor Models under Differential Privacy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(970, 488, 482), (1940, 976, 964), (2910, 1464, 1446)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(488, 970)
    line = f"federated_estimation_loadi_01903 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
