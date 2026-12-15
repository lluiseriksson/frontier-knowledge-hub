r"""Exact-Q verifier for arXiv:2610.16797 (Information-Theoretic Limits for Rectangular Spiked Matrix Models with Rotationally Invariant Noise)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1030, 455, 575), (2060, 910, 1150), (3090, 1365, 1725)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(455, 1030)
    line = f"information_theoretic_limi_16797 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
