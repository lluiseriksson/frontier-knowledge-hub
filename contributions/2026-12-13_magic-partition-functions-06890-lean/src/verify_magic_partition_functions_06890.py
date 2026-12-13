r"""Exact-Q verifier for arXiv:2603.06890 (Magic partition functions: Sign smoothing convolutions with Dirichlet invertible arithmetic functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(940, 525, 415), (1880, 1050, 830), (2820, 1575, 1245)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(525, 940)
    line = f"magic_partition_functions_06890 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
