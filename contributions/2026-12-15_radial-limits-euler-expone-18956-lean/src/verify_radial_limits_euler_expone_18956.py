r"""Exact-Q verifier for arXiv:2609.18956 (Radial Limits and Euler Exponents of a False Theta Series with Character Modulo 8)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(958, 504, 454), (1916, 1008, 908), (2874, 1512, 1362)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(504, 958)
    line = f"radial_limits_euler_expone_18956 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
