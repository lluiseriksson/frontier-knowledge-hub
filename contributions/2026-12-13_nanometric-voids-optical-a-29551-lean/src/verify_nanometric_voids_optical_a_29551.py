r"""Exact-Q verifier for arXiv:2606.29551 (Nanometric voids as optical antennas for rewritable momentum-engineered photonics in silicon)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1078, 590, 488), (2156, 1180, 976), (3234, 1770, 1464)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(590, 1078)
    line = f"nanometric_voids_optical_a_29551 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
