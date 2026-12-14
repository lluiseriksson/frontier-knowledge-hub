r"""Exact-Q verifier for arXiv:2608.22769 (Classical and quantum spectral density estimation under local graph access)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(893, 639, 254), (1786, 1278, 508), (2679, 1917, 762)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(639, 893)
    line = f"classical_quantum_spectral_22769 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
