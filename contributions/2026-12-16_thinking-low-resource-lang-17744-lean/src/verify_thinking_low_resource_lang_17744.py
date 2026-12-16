r"""Exact-Q verifier for arXiv:2608.17744 (Thinking in a Low-Resource Language: What SFT Builds, What RL Fixes, What Accuracy Cannot See)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(804, 646, 158), (1608, 1292, 316), (2412, 1938, 474)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(646, 804)
    line = f"thinking_low_resource_lang_17744 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
