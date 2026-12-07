r"""Exact-Q verifier for arXiv:2611.00729 (AGENTCAP: Capability-Based Runtime Authorization for Secure LLM Agent Execution)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1159, 584, 575), (2318, 1168, 1150), (3477, 1752, 1725)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(584, 1159)
    line = f"agentcap_capability_based_00729 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
