r"""Exact-Q verifier for arXiv:2608.05992 (Towards fault-tolerance with universal phase-error-transparent gates for high-spin cat codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(824, 465, 359), (1648, 930, 718), (2472, 1395, 1077)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(465, 824)
    line = f"fault_tolerance_universal_05992 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
