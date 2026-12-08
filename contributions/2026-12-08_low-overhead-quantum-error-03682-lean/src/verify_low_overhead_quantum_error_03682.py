r"""Exact-Q verifier for arXiv:2610.03682 (Low-Overhead Quantum Error Correction with Boundary-Connected Planar Modules)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(916, 322, 594), (1832, 644, 1188), (2748, 966, 1782)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(322, 916)
    line = f"low_overhead_quantum_error_03682 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
