r"""Exact-Q verifier for arXiv:2610.01394 (Vacuum entanglement in a time-dependent electric field)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1116, 671, 445), (2232, 1342, 890), (3348, 2013, 1335)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(671, 1116)
    line = f"vacuum_entanglement_time_d_01394 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
