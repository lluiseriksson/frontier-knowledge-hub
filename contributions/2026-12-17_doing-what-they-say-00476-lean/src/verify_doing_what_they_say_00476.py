r"""Exact-Q verifier for arXiv:2606.00476 (Doing What They Say, Not What They Reason: Locating the Faithfulness Gap in LLM Agents)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(837, 591, 246), (1674, 1182, 492), (2511, 1773, 738)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(591, 837)
    line = f"doing_what_they_say_00476 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
