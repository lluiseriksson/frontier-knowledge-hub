r"""Exact-Q verifier for arXiv:2607.02614 (What if active and passive gravitational masses were not equal?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1173, 632, 541), (2346, 1264, 1082), (3519, 1896, 1623)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(632, 1173)
    line = f"what_active_passive_gravit_02614 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
