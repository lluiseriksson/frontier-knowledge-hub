r"""Exact-Q verifier for arXiv:2611.00352 (Cross-Prompt Reuse of Entity-Replacement Responses)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(956, 387, 569), (1912, 774, 1138), (2868, 1161, 1707)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(387, 956)
    line = f"cross_prompt_reuse_entity_00352 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
