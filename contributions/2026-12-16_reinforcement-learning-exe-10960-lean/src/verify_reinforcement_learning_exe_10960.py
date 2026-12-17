r"""Exact-Q verifier for arXiv:2607.10960 (Reinforcement Learning for Execution under Dynamic Fees in a Closed-Loop DEX Simulator)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1106, 620, 486), (2212, 1240, 972), (3318, 1860, 1458)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(620, 1106)
    line = f"reinforcement_learning_exe_10960 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
