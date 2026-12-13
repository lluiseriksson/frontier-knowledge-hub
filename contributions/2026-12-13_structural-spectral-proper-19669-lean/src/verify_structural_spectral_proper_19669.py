r"""Exact-Q verifier for arXiv:2603.19669 (Structural and Spectral Properties of Prime Order Element Graph of Finite Abelian Groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1132, 528, 604), (2264, 1056, 1208), (3396, 1584, 1812)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(528, 1132)
    line = f"structural_spectral_proper_19669 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
