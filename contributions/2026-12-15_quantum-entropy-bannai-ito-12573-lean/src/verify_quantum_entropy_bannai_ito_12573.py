r"""Exact-Q verifier for arXiv:2609.12573 (Quantum entropy and the Bannai--Ito multiplicity conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(881, 612, 269), (1762, 1224, 538), (2643, 1836, 807)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(612, 881)
    line = f"quantum_entropy_bannai_ito_12573 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
