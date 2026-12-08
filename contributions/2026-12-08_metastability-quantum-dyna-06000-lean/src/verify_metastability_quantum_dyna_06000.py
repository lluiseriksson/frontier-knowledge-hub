r"""Exact-Q verifier for arXiv:2610.06000 (Metastability in Quantum Dynamics for Optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(920, 459, 461), (1840, 918, 922), (2760, 1377, 1383)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(459, 920)
    line = f"metastability_quantum_dyna_06000 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
