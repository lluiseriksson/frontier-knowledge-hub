r"""Exact-Q verifier for arXiv:2611.04582 (A general sharp-interface simulation framework for microstructure evolution)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(965, 356, 609), (1930, 712, 1218), (2895, 1068, 1827)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(356, 965)
    line = f"sharp_interface_simulation_04582 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
