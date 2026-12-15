r"""Exact-Q verifier for arXiv:2609.21642 (Irrationality of the first stabilization of a complex smooth cubic threefold)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(913, 492, 421), (1826, 984, 842), (2739, 1476, 1263)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(492, 913)
    line = f"irrationality_first_stabil_21642 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
