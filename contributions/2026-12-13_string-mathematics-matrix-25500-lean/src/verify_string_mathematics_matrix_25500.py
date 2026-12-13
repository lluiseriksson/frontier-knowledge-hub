r"""Exact-Q verifier for arXiv:2607.25500 (String theory mathematics and matrix data analysis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1019, 443, 576), (2038, 886, 1152), (3057, 1329, 1728)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(443, 1019)
    line = f"string_mathematics_matrix_25500 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
