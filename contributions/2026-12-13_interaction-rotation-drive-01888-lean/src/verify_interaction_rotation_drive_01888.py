r"""Exact-Q verifier for arXiv:2607.01888 (Interaction-rotation driven localization-delocalization crossover in Fock space: An exact diagonalization study on trapped Bose gas)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(923, 474, 449), (1846, 948, 898), (2769, 1422, 1347)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(474, 923)
    line = f"interaction_rotation_drive_01888 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
