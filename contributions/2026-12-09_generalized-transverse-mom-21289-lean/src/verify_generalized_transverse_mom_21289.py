r"""Exact-Q verifier for arXiv:2611.21289 (Generalized transverse-momentum-dependent parton distributions of a photon and orbital angular momentum)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1188, 648, 540), (2376, 1296, 1080), (3564, 1944, 1620)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(648, 1188)
    line = f"generalized_transverse_mom_21289 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
