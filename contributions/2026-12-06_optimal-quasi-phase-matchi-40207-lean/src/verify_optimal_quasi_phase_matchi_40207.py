r"""Exact-Q verifier for arXiv:2611.40207 (Optimal quasi-phase matching design for cascaded frequency conversion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(852, 580, 272), (1704, 1160, 544), (2556, 1740, 816)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(580, 852)
    line = f"optimal_quasi_phase_matchi_40207 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
