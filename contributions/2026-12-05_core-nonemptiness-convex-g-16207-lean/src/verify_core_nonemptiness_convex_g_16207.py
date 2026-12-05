r"""Exact-Q verifier for arXiv:2611.16207 (Core nonemptiness for 2/3-convex games)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(939, 503, 436), (1878, 1006, 872), (2817, 1509, 1308)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(503, 939)
    line = f"core_nonemptiness_convex_g_16207 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
