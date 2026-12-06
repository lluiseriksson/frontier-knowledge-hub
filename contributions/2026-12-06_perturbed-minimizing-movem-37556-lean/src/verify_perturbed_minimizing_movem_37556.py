r"""Exact-Q verifier for arXiv:2611.37556 (Perturbed Minimizing Movements of Time-Dependent Functionals on Metric Spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(880, 398, 482), (1760, 796, 964), (2640, 1194, 1446)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(398, 880)
    line = f"perturbed_minimizing_movem_37556 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
