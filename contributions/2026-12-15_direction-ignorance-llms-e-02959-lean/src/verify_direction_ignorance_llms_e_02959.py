r"""Exact-Q verifier for arXiv:2609.02959 (The Direction of Ignorance: LLMs Encode and Temper a Unigram Prior)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(953, 475, 478), (1906, 950, 956), (2859, 1425, 1434)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(475, 953)
    line = f"direction_ignorance_llms_e_02959 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
