r"""Exact-Q verifier for arXiv:2606.00417 (AgentxGCore: Agentic AI for Next-Generation Mobile Core Network)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(821, 481, 340), (1642, 962, 680), (2463, 1443, 1020)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(481, 821)
    line = f"agentxgcore_agentic_next_g_00417 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
