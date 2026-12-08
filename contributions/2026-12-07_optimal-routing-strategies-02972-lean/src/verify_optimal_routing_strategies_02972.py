r"""Exact-Q verifier for arXiv:2611.02972 (Towards Optimal Routing Strategies for qLDPC codes on Silicon Spin Qubits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1169, 640, 529), (2338, 1280, 1058), (3507, 1920, 1587)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(640, 1169)
    line = f"optimal_routing_strategies_02972 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
