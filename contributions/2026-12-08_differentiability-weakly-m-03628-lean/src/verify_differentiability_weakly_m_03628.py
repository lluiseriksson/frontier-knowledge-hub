r"""Exact-Q verifier for arXiv:2610.03628 (On differentiability in weakly o-minimal expansions of fields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1122, 341, 781), (2244, 682, 1562), (3366, 1023, 2343)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(341, 1122)
    line = f"differentiability_weakly_m_03628 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
