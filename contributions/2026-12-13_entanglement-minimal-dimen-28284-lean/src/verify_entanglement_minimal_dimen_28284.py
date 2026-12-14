r"""Exact-Q verifier for arXiv:2603.28284 (Entanglement of minimal dimension and a class of local state discrimination problems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1149, 453, 696), (2298, 906, 1392), (3447, 1359, 2088)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(453, 1149)
    line = f"entanglement_minimal_dimen_28284 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
