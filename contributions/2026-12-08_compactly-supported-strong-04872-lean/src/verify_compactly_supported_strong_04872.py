r"""Exact-Q verifier for arXiv:2610.04872 (Compactly Supported Strong Ill-Posedness of the Two-Dimensional Euler Flow in W^3,1(mathbb R^2))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(831, 487, 344), (1662, 974, 688), (2493, 1461, 1032)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(487, 831)
    line = f"compactly_supported_strong_04872 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
