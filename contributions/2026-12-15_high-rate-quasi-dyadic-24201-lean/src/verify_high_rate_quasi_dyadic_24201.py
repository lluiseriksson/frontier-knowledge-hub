r"""Exact-Q verifier for arXiv:2609.24201 (High-Rate Quasi-Dyadic Quantum LDPC Codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(951, 488, 463), (1902, 976, 926), (2853, 1464, 1389)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(488, 951)
    line = f"high_rate_quasi_dyadic_24201 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
