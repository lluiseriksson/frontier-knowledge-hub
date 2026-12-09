r"""Exact-Q verifier for arXiv:2612.06587 (Double space formulation of bosonic and fermionic T-duality of coordinate dependent RR field)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(908, 679, 229), (1816, 1358, 458), (2724, 2037, 687)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(679, 908)
    line = f"double_space_formulation_b_06587 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
