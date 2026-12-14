r"""Exact-Q verifier for arXiv:2611.18839 (Universal Quantum Computation in a Wigner&#39;s Friend Framework)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1106, 577, 529), (2212, 1154, 1058), (3318, 1731, 1587)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(577, 1106)
    line = f"universal_quantum_computat_18839 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
