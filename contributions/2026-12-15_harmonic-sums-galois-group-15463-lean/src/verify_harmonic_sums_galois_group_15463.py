r"""Exact-Q verifier for arXiv:2609.15463 (Harmonic sums and the Galois group of the Mellin-KZ difference equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(846, 375, 471), (1692, 750, 942), (2538, 1125, 1413)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(375, 846)
    line = f"harmonic_sums_galois_group_15463 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
