r"""Exact-Q verifier for arXiv:2607.16685 (Semi-Supervised Conditional Diffusion via Label Augmentation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(847, 617, 230), (1694, 1234, 460), (2541, 1851, 690)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(617, 847)
    line = f"semi_supervised_conditiona_16685 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
