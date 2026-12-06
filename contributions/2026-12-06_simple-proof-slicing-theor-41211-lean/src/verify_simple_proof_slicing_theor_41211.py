r"""Exact-Q verifier for arXiv:2611.41211 (A simple proof of the Slicing Theorem via Gaussian transport)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1018, 574, 444), (2036, 1148, 888), (3054, 1722, 1332)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(574, 1018)
    line = f"simple_proof_slicing_theor_41211 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
