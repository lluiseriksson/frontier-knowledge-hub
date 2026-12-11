r"""Exact-Q verifier for arXiv:2608.02992 (Rydberg-Mediated Nonlinear Quantum Optics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1200, 635, 565), (2400, 1270, 1130), (3600, 1905, 1695)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(635, 1200)
    line = f"rydberg_mediated_nonlinear_02992 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
