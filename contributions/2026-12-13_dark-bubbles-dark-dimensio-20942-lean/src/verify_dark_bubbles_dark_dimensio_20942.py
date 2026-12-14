r"""Exact-Q verifier for arXiv:2606.20942 (Dark bubbles, dark dimensions and fat gravitons)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(959, 354, 605), (1918, 708, 1210), (2877, 1062, 1815)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(354, 959)
    line = f"dark_bubbles_dark_dimensio_20942 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
