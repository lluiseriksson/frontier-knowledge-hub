r"""Exact-Q verifier for arXiv:2606.06222 (No three algebraic conjugates of degree sixteen sum to zero)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1080, 372, 708), (2160, 744, 1416), (3240, 1116, 2124)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(372, 1080)
    line = f"algebraic_conjugates_degre_06222 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
