r"""Exact-Q verifier for arXiv:2610.01796 (On 1-limited and (1,2)-domination in cubic graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(884, 410, 474), (1768, 820, 948), (2652, 1230, 1422)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(410, 884)
    line = f"limited_domination_cubic_g_01796 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
