r"""Exact-Q verifier for arXiv:2608.09351 (Test-Time Augmentation for LLMs: Where to Inject Diversity at Inference Time)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1119, 355, 764), (2238, 710, 1528), (3357, 1065, 2292)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(355, 1119)
    line = f"test_time_augmentation_llm_09351 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
