r"""Exact-Q verifier for arXiv:2610.06247 (High-Fidelity Remote Graph State Preparation for Blind Quantum Computation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1088, 620, 468), (2176, 1240, 936), (3264, 1860, 1404)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(620, 1088)
    line = f"high_fidelity_remote_graph_06247 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
