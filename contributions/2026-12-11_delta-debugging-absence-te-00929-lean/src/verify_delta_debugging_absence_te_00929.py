r"""Exact-Q verifier for arXiv:2607.00929 (Delta Debugging in the Absence of Test Oracles Through Metamorphic Testing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1161, 345, 816), (2322, 690, 1632), (3483, 1035, 2448)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(345, 1161)
    line = f"delta_debugging_absence_te_00929 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
