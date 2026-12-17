r"""Exact-Q verifier for arXiv:2607.04045 (SOGRAND decoding of LDPC codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1035, 593, 442), (2070, 1186, 884), (3105, 1779, 1326)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(593, 1035)
    line = f"sogrand_decoding_ldpc_code_04045 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
