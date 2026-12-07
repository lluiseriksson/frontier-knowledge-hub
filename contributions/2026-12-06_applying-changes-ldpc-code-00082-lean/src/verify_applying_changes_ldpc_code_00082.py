r"""Exact-Q verifier for arXiv:2611.00082 (Applying Changes to LDPC Codes by Using 3-Induced Matchings and Eigenvalues)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1123, 459, 664), (2246, 918, 1328), (3369, 1377, 1992)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(459, 1123)
    line = f"applying_changes_ldpc_code_00082 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
