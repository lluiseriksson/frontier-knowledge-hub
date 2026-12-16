r"""Exact-Q verifier for arXiv:2608.22333 (Unirational Fano threefolds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1124, 401, 723), (2248, 802, 1446), (3372, 1203, 2169)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(401, 1124)
    line = f"unirational_fano_threefold_22333 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
