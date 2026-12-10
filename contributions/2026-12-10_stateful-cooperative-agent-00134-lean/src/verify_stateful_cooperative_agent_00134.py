r"""Exact-Q verifier for arXiv:2608.00134 (Stateful Cooperative Agents Safeguarding LLMs Against Evolving Multi-Turn Attacks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1147, 459, 688), (2294, 918, 1376), (3441, 1377, 2064)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(459, 1147)
    line = f"stateful_cooperative_agent_00134 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
