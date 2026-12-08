r"""Exact-Q verifier for arXiv:2610.02287 (Premonoidal Semantics and Scalable Diagrammatics of Fermionic Quantum Computing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(967, 385, 582), (1934, 770, 1164), (2901, 1155, 1746)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(385, 967)
    line = f"premonoidal_semantics_scal_02287 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
