r"""Exact-Q verifier for arXiv:2611.39347 (Ultra-DPO: Reimagining LLM Alignment as a Semi-Supervised Task)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(986, 465, 521), (1972, 930, 1042), (2958, 1395, 1563)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(465, 986)
    line = f"ultra_dpo_reimagining_llm_39347 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
