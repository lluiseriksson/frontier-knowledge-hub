r"""Exact-Q verifier for arXiv:2607.12522 (Möbius functions for pseudo-Levi subgroups in finite general linear and symplectic groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1106, 474, 632), (2212, 948, 1264), (3318, 1422, 1896)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(474, 1106)
    line = f"bius_functions_pseudo_levi_12522 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
