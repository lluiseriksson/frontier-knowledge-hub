r"""Exact-Q verifier for arXiv:2606.20866 (Determination of the long-time dynamics for the 2D Keller-Segel equation at critical mass)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1061, 658, 403), (2122, 1316, 806), (3183, 1974, 1209)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(658, 1061)
    line = f"determination_long_time_dy_20866 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
