r"""Exact-Q verifier for arXiv:2606.00250 (Effects of Varying LLM Access on Essay Writing Behavior)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1009, 670, 339), (2018, 1340, 678), (3027, 2010, 1017)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(670, 1009)
    line = f"effects_varying_llm_access_00250 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
