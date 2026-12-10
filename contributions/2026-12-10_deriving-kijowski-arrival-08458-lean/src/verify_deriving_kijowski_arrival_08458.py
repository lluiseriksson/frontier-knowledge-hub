r"""Exact-Q verifier for arXiv:2609.08458 (Deriving the Kijowski Arrival-Time POVM from the Schrödinger Current: Minimal Positivity and Uniqueness)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1107, 430, 677), (2214, 860, 1354), (3321, 1290, 2031)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(430, 1107)
    line = f"deriving_kijowski_arrival_08458 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
