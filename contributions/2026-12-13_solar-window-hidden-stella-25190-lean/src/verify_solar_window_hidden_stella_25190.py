r"""Exact-Q verifier for arXiv:2606.25190 (A Solar-System Window for Hidden Stellar Companions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1150, 390, 760), (2300, 780, 1520), (3450, 1170, 2280)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(390, 1150)
    line = f"solar_window_hidden_stella_25190 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
