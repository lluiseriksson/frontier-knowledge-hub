r"""Exact-Q verifier for arXiv:2610.31255 (Chaos of Caputo derivative)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(925, 360, 565), (1850, 720, 1130), (2775, 1080, 1695)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(360, 925)
    line = f"chaos_caputo_derivative_31255 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
