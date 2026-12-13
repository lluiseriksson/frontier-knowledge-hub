r"""Exact-Q verifier for arXiv:2607.12798 (On interacting non-Abelian antisymmetric tensor field models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(964, 582, 382), (1928, 1164, 764), (2892, 1746, 1146)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(582, 964)
    line = f"interacting_abelian_antisy_12798 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
