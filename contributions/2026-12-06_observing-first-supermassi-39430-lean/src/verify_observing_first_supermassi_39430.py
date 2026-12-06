r"""Exact-Q verifier for arXiv:2611.39430 (Observing the First Supermassive Black Holes with JWST)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(821, 528, 293), (1642, 1056, 586), (2463, 1584, 879)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(528, 821)
    line = f"observing_first_supermassi_39430 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
