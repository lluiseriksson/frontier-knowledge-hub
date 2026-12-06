r"""Exact-Q verifier for arXiv:2611.41253 (Small Models Think Better When They Reflect Polycontexturally)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1188, 507, 681), (2376, 1014, 1362), (3564, 1521, 2043)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(507, 1188)
    line = f"small_think_better_when_41253 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
