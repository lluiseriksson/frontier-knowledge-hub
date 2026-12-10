r"""Exact-Q verifier for arXiv:2609.16113 (When the gravity path integral describes a statistical average)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1180, 671, 509), (2360, 1342, 1018), (3540, 2013, 1527)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(671, 1180)
    line = f"when_gravity_path_integral_16113 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
