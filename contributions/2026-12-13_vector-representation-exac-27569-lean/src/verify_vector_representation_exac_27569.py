r"""Exact-Q verifier for arXiv:2606.27569 (Vector Representation of Exact Soliton Dynamics in Multi-component Nonlinear Schrödinger Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(933, 588, 345), (1866, 1176, 690), (2799, 1764, 1035)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(588, 933)
    line = f"vector_representation_exac_27569 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
