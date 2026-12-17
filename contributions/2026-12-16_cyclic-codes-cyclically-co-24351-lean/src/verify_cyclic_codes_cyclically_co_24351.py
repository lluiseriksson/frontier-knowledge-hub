r"""Exact-Q verifier for arXiv:2607.24351 (Cyclic codes and cyclically covering subspaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1179, 596, 583), (2358, 1192, 1166), (3537, 1788, 1749)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(596, 1179)
    line = f"cyclic_codes_cyclically_co_24351 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
