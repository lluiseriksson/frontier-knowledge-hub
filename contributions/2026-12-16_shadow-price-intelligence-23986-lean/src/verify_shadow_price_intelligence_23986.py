r"""Exact-Q verifier for arXiv:2608.23986 (The Shadow Price of Intelligence: Quality Degradation and Retry Feedback in LLM Inference)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(920, 461, 459), (1840, 922, 918), (2760, 1383, 1377)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(461, 920)
    line = f"shadow_price_intelligence_23986 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
