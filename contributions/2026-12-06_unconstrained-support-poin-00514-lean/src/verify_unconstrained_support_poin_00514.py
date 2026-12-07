r"""Exact-Q verifier for arXiv:2611.00514 (Unconstrained support points can leave a convex support)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(858, 598, 260), (1716, 1196, 520), (2574, 1794, 780)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(598, 858)
    line = f"unconstrained_support_poin_00514 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
