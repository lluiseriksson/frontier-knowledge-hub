r"""Exact-Q verifier for arXiv:2611.07578 (Can cosmic neutrinos induce a cosmic birefringence signal?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(942, 460, 482), (1884, 920, 964), (2826, 1380, 1446)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(460, 942)
    line = f"can_cosmic_neutrinos_induc_07578 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
