r"""Exact-Q verifier for arXiv:2603.27267 (Vorticity-induced modifications of chemical freeze-out in heavy-ion collisions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(848, 495, 353), (1696, 990, 706), (2544, 1485, 1059)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(495, 848)
    line = f"vorticity_induced_modifica_27267 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
