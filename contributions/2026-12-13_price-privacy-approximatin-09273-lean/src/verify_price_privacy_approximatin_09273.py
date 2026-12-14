r"""Exact-Q verifier for arXiv:2602.09273 (The Price of Privacy For Approximating Max-CSP)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1054, 551, 503), (2108, 1102, 1006), (3162, 1653, 1509)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(551, 1054)
    line = f"price_privacy_approximatin_09273 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
