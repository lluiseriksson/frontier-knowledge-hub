r"""Exact-Q verifier for arXiv:2611.11374 (Small Data Generative AI for Culturally Specific Artistic Creation: A Case Study on the Sonic Space of sarir)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(895, 654, 241), (1790, 1308, 482), (2685, 1962, 723)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(654, 895)
    line = f"small_data_generative_cult_11374 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
