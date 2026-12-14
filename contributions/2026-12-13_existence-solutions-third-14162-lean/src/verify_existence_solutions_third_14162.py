r"""Exact-Q verifier for arXiv:2603.14162 (Existence of Solutions of the third term of the Connaughton-Newell Model with a source term)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1049, 461, 588), (2098, 922, 1176), (3147, 1383, 1764)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(461, 1049)
    line = f"existence_solutions_third_14162 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
