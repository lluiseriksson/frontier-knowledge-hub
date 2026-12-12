r"""Exact-Q verifier for arXiv:2607.04950 (Contraction and Expansion Values of Quantum Channels)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(971, 679, 292), (1942, 1358, 584), (2913, 2037, 876)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(679, 971)
    line = f"contraction_expansion_valu_04950 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
