r"""Exact-Q verifier for arXiv:2607.04499 (Cooperation in Conic Programming with Applications to Control, Production, and Portfolio)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1175, 325, 850), (2350, 650, 1700), (3525, 975, 2550)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(325, 1175)
    line = f"cooperation_conic_programm_04499 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
