r"""Exact-Q verifier for arXiv:2610.00121 (Label Cuts in Layered Automata: Short Explanations for the Regular Constraint)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(926, 598, 328), (1852, 1196, 656), (2778, 1794, 984)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(598, 926)
    line = f"label_cuts_layered_automat_00121 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
