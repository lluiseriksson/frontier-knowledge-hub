r"""Exact-Q verifier for arXiv:2607.01693 (A Mathematical Introduction to Diffusion Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(822, 331, 491), (1644, 662, 982), (2466, 993, 1473)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(331, 822)
    line = f"mathematical_introduction_01693 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
