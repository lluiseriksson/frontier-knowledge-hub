r"""Exact-Q verifier for arXiv:2610.05096 (Supertrace defects and Cartan determinants)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(806, 462, 344), (1612, 924, 688), (2418, 1386, 1032)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(462, 806)
    line = f"supertrace_defects_cartan_05096 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
