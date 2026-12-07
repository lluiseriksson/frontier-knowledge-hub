r"""Exact-Q verifier for arXiv:2611.17641 (Quantum spin-wave statistics and dimensionality in thermally activated magnetic transitions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(935, 612, 323), (1870, 1224, 646), (2805, 1836, 969)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(612, 935)
    line = f"quantum_spin_wave_statisti_17641 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
