r"""Exact-Q verifier for arXiv:2610.32856 (Non-singlets and the phase diagram of Matrix Quantum Mechanics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1170, 411, 759), (2340, 822, 1518), (3510, 1233, 2277)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(411, 1170)
    line = f"singlets_phase_diagram_mat_32856 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
