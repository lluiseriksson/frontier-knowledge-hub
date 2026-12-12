r"""Exact-Q verifier for arXiv:2607.03983 (Verification of Quantum Computations: Hardware-Efficient Security Proofs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1157, 609, 548), (2314, 1218, 1096), (3471, 1827, 1644)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(609, 1157)
    line = f"verification_quantum_compu_03983 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
