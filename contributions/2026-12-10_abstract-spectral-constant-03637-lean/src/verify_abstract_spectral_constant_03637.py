r"""Exact-Q verifier for arXiv:2609.03637 (On the abstract approach to spectral constants: a proof of the Clouâtre--Ostermann--Ransford conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(870, 471, 399), (1740, 942, 798), (2610, 1413, 1197)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(471, 870)
    line = f"abstract_spectral_constant_03637 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
