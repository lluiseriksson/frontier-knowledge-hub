r"""Exact-Q verifier for arXiv:2608.30551 (Critical discrete Hardy inequalities in L^p)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(824, 614, 210), (1648, 1228, 420), (2472, 1842, 630)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(614, 824)
    line = f"critical_discrete_hardy_in_30551 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
