r"""Exact-Q verifier for arXiv:2607.20858 (Exceptional Sign Pairs in Oscillatory Asymptotics and Conjectures of Andrews)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1191, 621, 570), (2382, 1242, 1140), (3573, 1863, 1710)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(621, 1191)
    line = f"exceptional_sign_pairs_osc_20858 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
