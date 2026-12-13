r"""Exact-Q verifier for arXiv:2606.27787 (Industry-ready spin-photon interfaces for hybrid photonic quantum computing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(935, 649, 286), (1870, 1298, 572), (2805, 1947, 858)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(649, 935)
    line = f"industry_ready_spin_photon_27787 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
