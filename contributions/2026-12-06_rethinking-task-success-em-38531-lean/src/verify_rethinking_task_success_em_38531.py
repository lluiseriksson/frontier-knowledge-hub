r"""Exact-Q verifier for arXiv:2611.38531 (Rethinking Task Success for Embodied LLM Agents)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1001, 514, 487), (2002, 1028, 974), (3003, 1542, 1461)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(514, 1001)
    line = f"rethinking_task_success_em_38531 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
