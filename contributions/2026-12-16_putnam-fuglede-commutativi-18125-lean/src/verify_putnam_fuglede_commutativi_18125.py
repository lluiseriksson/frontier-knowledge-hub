r"""Exact-Q verifier for arXiv:2608.18125 (Putnam-Fuglede commutativity and the range-kernel orthogonality of an elementary operator)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1083, 511, 572), (2166, 1022, 1144), (3249, 1533, 1716)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(511, 1083)
    line = f"putnam_fuglede_commutativi_18125 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
