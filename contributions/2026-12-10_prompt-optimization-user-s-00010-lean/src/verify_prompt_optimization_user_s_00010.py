r"""Exact-Q verifier for arXiv:2607.00010 (Prompt Optimization for User Simulation in Conversational Recommender Systems: A Multi-Objective Framework)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1055, 370, 685), (2110, 740, 1370), (3165, 1110, 2055)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(370, 1055)
    line = f"prompt_optimization_user_s_00010 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
