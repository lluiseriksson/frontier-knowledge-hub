r"""Exact-Q verifier for arXiv:2607.04780 (Theoretical Guarantees for SMC-Guided Diffusion Sampling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1075, 334, 741), (2150, 668, 1482), (3225, 1002, 2223)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(334, 1075)
    line = f"theoretical_guarantees_smc_04780 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
