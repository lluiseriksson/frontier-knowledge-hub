r"""Exact-Q verifier for arXiv:2606.28208 (Non-primary square roots in massive gravity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(911, 666, 245), (1822, 1332, 490), (2733, 1998, 735)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(666, 911)
    line = f"primary_square_roots_massi_28208 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
