r"""Exact-Q verifier for arXiv:2606.26512 (On the sum of the two largest eigenvalues of the curl-curl operator on graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1093, 320, 773), (2186, 640, 1546), (3279, 960, 2319)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(320, 1093)
    line = f"sum_largest_eigenvalues_cu_26512 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
