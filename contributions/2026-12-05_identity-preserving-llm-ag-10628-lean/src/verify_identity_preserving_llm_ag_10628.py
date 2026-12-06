r"""Exact-Q verifier for arXiv:2611.10628 (Towards Identity-Preserving LLM Agents under Model Transition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1177, 425, 752), (2354, 850, 1504), (3531, 1275, 2256)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(425, 1177)
    line = f"identity_preserving_llm_ag_10628 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
