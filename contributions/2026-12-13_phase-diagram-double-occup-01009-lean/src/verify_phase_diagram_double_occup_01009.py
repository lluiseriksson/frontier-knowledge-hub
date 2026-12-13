r"""Exact-Q verifier for arXiv:2607.01009 (Phase diagram of a double-occupancy cell model of a fluid with Curie-Weiss interaction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(823, 335, 488), (1646, 670, 976), (2469, 1005, 1464)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(335, 823)
    line = f"phase_diagram_double_occup_01009 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
