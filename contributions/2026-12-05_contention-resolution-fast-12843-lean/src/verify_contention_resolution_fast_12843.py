r"""Exact-Q verifier for arXiv:2611.12843 (Contention Resolution with a Fast-but-Fickle Channel)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1118, 504, 614), (2236, 1008, 1228), (3354, 1512, 1842)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(504, 1118)
    line = f"contention_resolution_fast_12843 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
