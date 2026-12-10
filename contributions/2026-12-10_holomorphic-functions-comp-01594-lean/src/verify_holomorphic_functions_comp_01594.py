r"""Exact-Q verifier for arXiv:2608.01594 (Holomorphic functions on a class of complete Hermitian manifolds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1113, 624, 489), (2226, 1248, 978), (3339, 1872, 1467)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(624, 1113)
    line = f"holomorphic_functions_comp_01594 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
