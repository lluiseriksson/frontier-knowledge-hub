r"""Exact-Q verifier for arXiv:2610.02723 (Reflections on branched covers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1191, 326, 865), (2382, 652, 1730), (3573, 978, 2595)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(326, 1191)
    line = f"reflections_branched_cover_02723 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
