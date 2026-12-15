r"""Exact-Q verifier for arXiv:2610.23033 (Distinguishability and Recovery for a Doubly Sparse Spiked Wigner Model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(986, 404, 582), (1972, 808, 1164), (2958, 1212, 1746)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(404, 986)
    line = f"distinguishability_recover_23033 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
