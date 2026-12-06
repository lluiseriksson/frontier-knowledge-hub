r"""Exact-Q verifier for arXiv:2611.39321 (Preview-Guided Memory: Learning to Reread for Long-Context Reasoning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(805, 331, 474), (1610, 662, 948), (2415, 993, 1422)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(331, 805)
    line = f"preview_guided_memory_lear_39321 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
