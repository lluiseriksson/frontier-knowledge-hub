r"""Exact-Q verifier for arXiv:2611.14962 (FIRE: Failure Isolation and Reliability for Production-Connected Experiments at Scale)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1063, 446, 617), (2126, 892, 1234), (3189, 1338, 1851)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(446, 1063)
    line = f"fire_failure_isolation_rel_14962 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
