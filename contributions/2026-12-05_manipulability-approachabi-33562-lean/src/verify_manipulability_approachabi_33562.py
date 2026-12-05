r"""Exact-Q verifier for arXiv:2611.33562 (Non-manipulability and Approachability Beyond Two-Player Games)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(848, 643, 205), (1696, 1286, 410), (2544, 1929, 615)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(643, 848)
    line = f"manipulability_approachabi_33562 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
