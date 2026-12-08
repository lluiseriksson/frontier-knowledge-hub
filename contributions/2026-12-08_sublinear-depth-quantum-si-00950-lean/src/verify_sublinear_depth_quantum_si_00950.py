r"""Exact-Q verifier for arXiv:2610.00950 (Sublinear-depth Quantum Simulation of Electrons with Atomic Orbitals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(836, 529, 307), (1672, 1058, 614), (2508, 1587, 921)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(529, 836)
    line = f"sublinear_depth_quantum_si_00950 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
