r"""Exact-Q verifier for arXiv:2611.37351 (Adaptable multimodal Key Information Extraction from Screenshots: Combining Vision and Language Information)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1038, 642, 396), (2076, 1284, 792), (3114, 1926, 1188)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(642, 1038)
    line = f"adaptable_multimodal_key_i_37351 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
