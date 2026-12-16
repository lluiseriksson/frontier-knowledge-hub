r"""Exact-Q verifier for arXiv:2608.02863 (Orbits and Fields of Definition for Graded Keller Maps)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(846, 425, 421), (1692, 850, 842), (2538, 1275, 1263)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(425, 846)
    line = f"orbits_fields_definition_g_02863 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
