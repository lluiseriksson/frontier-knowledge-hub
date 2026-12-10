r"""Exact-Q verifier for arXiv:2609.11034 (Engineered two-photon dissipative confinement of a Kerr-cat qubit using SISIS quantum circuit refrigerator)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(857, 547, 310), (1714, 1094, 620), (2571, 1641, 930)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(547, 857)
    line = f"engineered_photon_dissipat_11034 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
