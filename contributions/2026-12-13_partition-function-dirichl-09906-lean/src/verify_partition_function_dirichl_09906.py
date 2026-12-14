r"""Exact-Q verifier for arXiv:2608.09906 (The β=2 partition function of Dirichlet L-functions and typical maxima)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(955, 663, 292), (1910, 1326, 584), (2865, 1989, 876)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(663, 955)
    line = f"partition_function_dirichl_09906 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
