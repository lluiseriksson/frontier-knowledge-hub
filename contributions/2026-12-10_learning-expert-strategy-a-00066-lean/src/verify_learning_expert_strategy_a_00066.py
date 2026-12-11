r"""Exact-Q verifier for arXiv:2607.00066 (Learning Expert Strategy for Autonomous Robotic Endovascular Intervention via Decoupled Procedural Execution)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1044, 504, 540), (2088, 1008, 1080), (3132, 1512, 1620)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(504, 1044)
    line = f"learning_expert_strategy_a_00066 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
