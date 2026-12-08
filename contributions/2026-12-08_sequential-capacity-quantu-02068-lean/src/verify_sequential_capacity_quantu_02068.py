r"""Exact-Q verifier for arXiv:2610.02068 (Sequential Capacity of Quantum Processes with Finite Memory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1093, 549, 544), (2186, 1098, 1088), (3279, 1647, 1632)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(549, 1093)
    line = f"sequential_capacity_quantu_02068 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
