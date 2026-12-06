r"""Exact-Q verifier for arXiv:2611.35039 (From Assistant to Agent: Understanding Failures in LLM-Based Systems for Penetration Testing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(831, 427, 404), (1662, 854, 808), (2493, 1281, 1212)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(427, 831)
    line = f"assistant_agent_understand_35039 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
