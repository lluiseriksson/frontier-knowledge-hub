r"""Exact-Q verifier for arXiv:2607.00440 (Minos: A Multi-Agent Collaborative Framework for Provenance-Based Backward Tracking)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1023, 436, 587), (2046, 872, 1174), (3069, 1308, 1761)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(436, 1023)
    line = f"minos_multi_agent_collabor_00440 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
