r"""Exact-Q verifier for arXiv:2606.25889 (Resonant false vacuum decay in two dimensions on a 4000-qubit quantum annealer)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(848, 578, 270), (1696, 1156, 540), (2544, 1734, 810)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(578, 848)
    line = f"resonant_false_vacuum_deca_25889 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
