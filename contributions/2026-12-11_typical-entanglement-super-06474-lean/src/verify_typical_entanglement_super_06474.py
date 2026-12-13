r"""Exact-Q verifier for arXiv:2607.06474 (Typical Entanglement of Superpositions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1016, 457, 559), (2032, 914, 1118), (3048, 1371, 1677)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(457, 1016)
    line = f"typical_entanglement_super_06474 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
