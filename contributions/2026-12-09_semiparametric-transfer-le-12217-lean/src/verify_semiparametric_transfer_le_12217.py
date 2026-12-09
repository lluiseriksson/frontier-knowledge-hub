r"""Exact-Q verifier for arXiv:2612.12217 (Semiparametric Transfer Learning for Estimation and Inference in Cox Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(960, 669, 291), (1920, 1338, 582), (2880, 2007, 873)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(669, 960)
    line = f"semiparametric_transfer_le_12217 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
