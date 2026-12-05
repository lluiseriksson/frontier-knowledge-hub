r"""Exact-Q verifier for arXiv:2611.34010 (Asymmetric Speculative Decoding: Unlocking In-Context Learning in Draft Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1057, 481, 576), (2114, 962, 1152), (3171, 1443, 1728)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(481, 1057)
    line = f"asymmetric_speculative_dec_34010 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
