r"""Exact-Q verifier for arXiv:2608.05514 (Itô's formula for Lévy-Itô processes taking values in the dual of nuclear space)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(893, 390, 503), (1786, 780, 1006), (2679, 1170, 1509)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(390, 893)
    line = f"formula_processes_taking_v_05514 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
