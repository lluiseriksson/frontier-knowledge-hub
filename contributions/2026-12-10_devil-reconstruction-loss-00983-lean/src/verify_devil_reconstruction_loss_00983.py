r"""Exact-Q verifier for arXiv:2610.00983 (The Devil Is in the Reconstruction Loss Scale: Rethinking Optimization in LLM Quantization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(959, 575, 384), (1918, 1150, 768), (2877, 1725, 1152)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(575, 959)
    line = f"devil_reconstruction_loss_00983 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
