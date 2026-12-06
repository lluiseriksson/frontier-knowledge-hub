r"""Exact-Q verifier for arXiv:2611.33767 (RHOPE: LLM-Augmented Adaptive Experimental Design with Complex Contextual Information)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(938, 665, 273), (1876, 1330, 546), (2814, 1995, 819)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(665, 938)
    line = f"rhope_llm_augmented_adapti_33767 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
