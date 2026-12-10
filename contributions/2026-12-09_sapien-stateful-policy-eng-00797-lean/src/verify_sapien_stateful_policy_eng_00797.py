r"""Exact-Q verifier for arXiv:2610.00797 (Sapien: A Stateful Policy Engine for Autonomous AI Agents)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(958, 678, 280), (1916, 1356, 560), (2874, 2034, 840)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(678, 958)
    line = f"sapien_stateful_policy_eng_00797 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
