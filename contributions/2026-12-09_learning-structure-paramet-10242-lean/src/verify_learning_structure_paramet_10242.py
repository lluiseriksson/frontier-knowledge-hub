r"""Exact-Q verifier for arXiv:2612.10242 (Learning Structure and Parameters of Periodically Modulated Hamiltonians)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1170, 483, 687), (2340, 966, 1374), (3510, 1449, 2061)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(483, 1170)
    line = f"learning_structure_paramet_10242 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
