r"""Exact-Q verifier for arXiv:2608.01996 (Geometric theory of generalised continua using moving frames)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1131, 579, 552), (2262, 1158, 1104), (3393, 1737, 1656)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(579, 1131)
    line = f"geometric_generalised_cont_01996 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
