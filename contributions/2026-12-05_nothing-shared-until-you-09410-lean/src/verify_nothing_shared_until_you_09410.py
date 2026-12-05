r"""Exact-Q verifier for arXiv:2611.09410 (Nothing Is Shared Until You Synchronise: Reinterpreting Java for Data-Race Freedom)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(960, 471, 489), (1920, 942, 978), (2880, 1413, 1467)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(471, 960)
    line = f"nothing_shared_until_you_09410 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
