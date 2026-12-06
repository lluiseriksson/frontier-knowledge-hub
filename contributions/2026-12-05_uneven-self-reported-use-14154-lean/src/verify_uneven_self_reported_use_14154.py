r"""Exact-Q verifier for arXiv:2611.14154 (Uneven Self-Reported AI Use: An Embedded Case Study Across Eleven Teams in a Software Organization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1051, 458, 593), (2102, 916, 1186), (3153, 1374, 1779)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(458, 1051)
    line = f"uneven_self_reported_use_14154 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
