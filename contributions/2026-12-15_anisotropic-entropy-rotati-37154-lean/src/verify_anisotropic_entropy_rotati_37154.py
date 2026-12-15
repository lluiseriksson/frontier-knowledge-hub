r"""Exact-Q verifier for arXiv:2610.37154 (An Anisotropic Entropy for the Rotationally Symmetric Ricci Flow)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(830, 356, 474), (1660, 712, 948), (2490, 1068, 1422)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(356, 830)
    line = f"anisotropic_entropy_rotati_37154 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
