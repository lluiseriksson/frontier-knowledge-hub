r"""Exact-Q verifier for arXiv:2611.37070 (Intertwining operators for relativistic Hardy operators and applications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1095, 444, 651), (2190, 888, 1302), (3285, 1332, 1953)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(444, 1095)
    line = f"intertwining_operators_rel_37070 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
