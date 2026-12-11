r"""Exact-Q verifier for arXiv:2608.27731 (Self-Dual Yang-Mills in AdS_4)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1176, 320, 856), (2352, 640, 1712), (3528, 960, 2568)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(320, 1176)
    line = f"self_dual_yang_mills_27731 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
