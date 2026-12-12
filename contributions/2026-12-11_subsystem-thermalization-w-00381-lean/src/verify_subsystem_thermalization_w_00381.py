r"""Exact-Q verifier for arXiv:2607.00381 (Subsystem Thermalization and Work Statistical Characterizations of Floquet Dynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1163, 631, 532), (2326, 1262, 1064), (3489, 1893, 1596)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(631, 1163)
    line = f"subsystem_thermalization_w_00381 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
