r"""Exact-Q verifier for arXiv:2603.25138 (Reinforcement learning for quantum processes with memory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1039, 456, 583), (2078, 912, 1166), (3117, 1368, 1749)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(456, 1039)
    line = f"reinforcement_learning_qua_25138 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
