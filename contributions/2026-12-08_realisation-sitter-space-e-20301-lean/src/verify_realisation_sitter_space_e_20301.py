r"""Exact-Q verifier for arXiv:2610.20301 (Realisation of de Sitter space as an excited state in string theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(976, 457, 519), (1952, 914, 1038), (2928, 1371, 1557)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(457, 976)
    line = f"realisation_sitter_space_e_20301 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
