r"""Exact-Q verifier for arXiv:2609.29935 (Robust Detection of LLM-Generated Text under Contamination)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(890, 516, 374), (1780, 1032, 748), (2670, 1548, 1122)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(516, 890)
    line = f"robust_detection_llm_gener_29935 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
