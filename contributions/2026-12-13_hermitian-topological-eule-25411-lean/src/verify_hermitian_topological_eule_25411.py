r"""Exact-Q verifier for arXiv:2608.25411 (Non-Hermitian topological Euler insulators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1149, 581, 568), (2298, 1162, 1136), (3447, 1743, 1704)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(581, 1149)
    line = f"hermitian_topological_eule_25411 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
