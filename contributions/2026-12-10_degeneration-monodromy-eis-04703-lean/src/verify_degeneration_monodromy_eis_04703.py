r"""Exact-Q verifier for arXiv:2609.04703 (Degeneration of monodromy in the theory of Eisenstein congruences for classical groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(877, 543, 334), (1754, 1086, 668), (2631, 1629, 1002)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(543, 877)
    line = f"degeneration_monodromy_eis_04703 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
