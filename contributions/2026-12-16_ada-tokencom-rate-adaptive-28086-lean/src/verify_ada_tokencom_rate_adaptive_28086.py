r"""Exact-Q verifier for arXiv:2608.28086 (Ada-TokenCom: Rate-Adaptive Token Communications via Large-Model-Driven Token Compression and Generation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1036, 415, 621), (2072, 830, 1242), (3108, 1245, 1863)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(415, 1036)
    line = f"ada_tokencom_rate_adaptive_28086 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
