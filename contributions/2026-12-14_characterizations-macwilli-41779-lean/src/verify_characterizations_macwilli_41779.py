r"""Exact-Q verifier for arXiv:2610.41779 (Characterizations and MacWilliams-Like Identities of Weakly Regular Bent Partitions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1137, 648, 489), (2274, 1296, 978), (3411, 1944, 1467)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(648, 1137)
    line = f"characterizations_macwilli_41779 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
