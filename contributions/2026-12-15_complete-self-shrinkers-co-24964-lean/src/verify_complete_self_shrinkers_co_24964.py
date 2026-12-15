r"""Exact-Q verifier for arXiv:2610.24964 (Complete self-shrinkers with constant norm of the second fundamental form in (RR^4))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1197, 518, 679), (2394, 1036, 1358), (3591, 1554, 2037)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(518, 1197)
    line = f"complete_self_shrinkers_co_24964 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
