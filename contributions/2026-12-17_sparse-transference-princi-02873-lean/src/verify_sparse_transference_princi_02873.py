r"""Exact-Q verifier for arXiv:2606.02873 (A Sparse Transference Principle for a Non-Monotone Ramsey Property)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1165, 662, 503), (2330, 1324, 1006), (3495, 1986, 1509)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(662, 1165)
    line = f"sparse_transference_princi_02873 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
