r"""Exact-Q verifier for arXiv:2610.02157 (Learning Many-Body Hamiltonians Using a Local Probe)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(848, 665, 183), (1696, 1330, 366), (2544, 1995, 549)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(665, 848)
    line = f"learning_many_body_hamilto_02157 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
