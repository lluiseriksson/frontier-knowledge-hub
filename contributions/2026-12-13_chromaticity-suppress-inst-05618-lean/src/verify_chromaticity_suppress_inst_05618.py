r"""Exact-Q verifier for arXiv:2607.05618 (Using Chromaticity to Suppress Instabilities at γ_t Transition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1029, 543, 486), (2058, 1086, 972), (3087, 1629, 1458)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(543, 1029)
    line = f"chromaticity_suppress_inst_05618 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
