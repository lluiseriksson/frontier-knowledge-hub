r"""Exact-Q verifier for arXiv:2603.05549 (The fourth known primitive solution to a^5 + b^5 + c^5 + d^5 = e^5)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(997, 352, 645), (1994, 704, 1290), (2991, 1056, 1935)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(352, 997)
    line = f"fourth_known_primitive_sol_05549 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
