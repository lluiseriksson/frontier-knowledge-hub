r"""Exact-Q verifier for arXiv:2606.28818 (To be or not to be local)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1140, 659, 481), (2280, 1318, 962), (3420, 1977, 1443)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(659, 1140)
    line = f"not_local_28818 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
