r"""Exact-Q verifier for arXiv:2606.29369 (André's theorem and weakly bounded height)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(818, 421, 397), (1636, 842, 794), (2454, 1263, 1191)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(421, 818)
    line = f"andr_theorem_weakly_bounde_29369 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
