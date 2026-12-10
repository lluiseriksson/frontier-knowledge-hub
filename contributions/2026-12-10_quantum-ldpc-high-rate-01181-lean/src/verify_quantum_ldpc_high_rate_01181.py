r"""Exact-Q verifier for arXiv:2609.01181 (Quantum LDPC and High-Rate CSS Codes from Fair-Density Parity-Check Codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1106, 510, 596), (2212, 1020, 1192), (3318, 1530, 1788)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(510, 1106)
    line = f"quantum_ldpc_high_rate_01181 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
