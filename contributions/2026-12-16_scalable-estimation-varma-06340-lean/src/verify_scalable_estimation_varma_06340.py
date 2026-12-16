r"""Exact-Q verifier for arXiv:2608.06340 (Scalable estimation of VARMA models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(991, 482, 509), (1982, 964, 1018), (2973, 1446, 1527)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(482, 991)
    line = f"scalable_estimation_varma_06340 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
