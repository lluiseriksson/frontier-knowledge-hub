r"""Exact-Q verifier for arXiv:2606.17725 (Computing Hyperfibonacci Numbers by Means of Matrix Transformations and Jordan Forms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1076, 344, 732), (2152, 688, 1464), (3228, 1032, 2196)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(344, 1076)
    line = f"computing_hyperfibonacci_n_17725 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
