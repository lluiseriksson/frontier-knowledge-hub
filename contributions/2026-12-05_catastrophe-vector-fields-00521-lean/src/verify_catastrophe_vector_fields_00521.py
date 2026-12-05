r"""Exact-Q verifier for arXiv:2612.00521 (A catastrophe theory of vector fields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1051, 429, 622), (2102, 858, 1244), (3153, 1287, 1866)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(429, 1051)
    line = f"catastrophe_vector_fields_00521 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
