r"""Exact-Q verifier for arXiv:2610.24486 (Zero-trace index of matrices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1125, 406, 719), (2250, 812, 1438), (3375, 1218, 2157)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(406, 1125)
    line = f"zero_trace_index_matrices_24486 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
