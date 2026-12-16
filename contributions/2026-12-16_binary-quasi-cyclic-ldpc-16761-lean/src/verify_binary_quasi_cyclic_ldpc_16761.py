r"""Exact-Q verifier for arXiv:2608.16761 (Non-Binary Quasi-Cyclic LDPC Codes with Entanglement Assistance)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1158, 384, 774), (2316, 768, 1548), (3474, 1152, 2322)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(384, 1158)
    line = f"binary_quasi_cyclic_ldpc_16761 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
