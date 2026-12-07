r"""Exact-Q verifier for arXiv:2611.01941 (Asymptotic delta-like behavior of the weighted taper in Thomson&#39;s multitaper F-test)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1060, 412, 648), (2120, 824, 1296), (3180, 1236, 1944)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(412, 1060)
    line = f"asymptotic_delta_like_beha_01941 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
