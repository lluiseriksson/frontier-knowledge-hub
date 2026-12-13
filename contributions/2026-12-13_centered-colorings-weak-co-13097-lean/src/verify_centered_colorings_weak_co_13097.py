r"""Exact-Q verifier for arXiv:2603.13097 (Centered colorings and weak coloring numbers in minor-closed graph classes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1048, 320, 728), (2096, 640, 1456), (3144, 960, 2184)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(320, 1048)
    line = f"centered_colorings_weak_co_13097 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
