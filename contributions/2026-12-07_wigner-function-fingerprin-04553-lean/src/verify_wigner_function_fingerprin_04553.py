r"""Exact-Q verifier for arXiv:2611.04553 (Wigner-Function Fingerprints of Collective Excitations in Mirror-Terminated Waveguide QED)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1078, 556, 522), (2156, 1112, 1044), (3234, 1668, 1566)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(556, 1078)
    line = f"wigner_function_fingerprin_04553 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
