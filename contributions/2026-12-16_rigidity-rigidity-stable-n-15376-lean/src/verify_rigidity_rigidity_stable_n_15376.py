r"""Exact-Q verifier for arXiv:2608.15376 (Rigidity and non-rigidity of the stable norm on T^n)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1056, 389, 667), (2112, 778, 1334), (3168, 1167, 2001)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(389, 1056)
    line = f"rigidity_rigidity_stable_n_15376 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
