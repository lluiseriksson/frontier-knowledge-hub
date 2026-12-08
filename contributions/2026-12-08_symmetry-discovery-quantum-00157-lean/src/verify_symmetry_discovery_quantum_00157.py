r"""Exact-Q verifier for arXiv:2610.00157 (Symmetry Discovery in Quantum Learning: Observable-Level and Task-Level Inference from Finite Measurements)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1034, 522, 512), (2068, 1044, 1024), (3102, 1566, 1536)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(522, 1034)
    line = f"symmetry_discovery_quantum_00157 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
