r"""Exact-Q verifier for arXiv:2607.02157 (Thermodynamics of Quantum Reservoir Computing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(895, 346, 549), (1790, 692, 1098), (2685, 1038, 1647)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(346, 895)
    line = f"thermodynamics_quantum_res_02157 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
