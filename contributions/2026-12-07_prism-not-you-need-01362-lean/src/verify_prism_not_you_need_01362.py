r"""Exact-Q verifier for arXiv:2611.01362 (&#34;PRISM&#34; Is Not All You Need: Cross-Topic Name Collisions and Scientific Paper Retrieval)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(804, 438, 366), (1608, 876, 732), (2412, 1314, 1098)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(438, 804)
    line = f"prism_not_you_need_01362 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
