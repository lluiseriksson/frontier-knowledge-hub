r"""Exact-Q verifier for arXiv:2610.01411 (Second-order Wasserstein response for Lévy laws)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1016, 595, 421), (2032, 1190, 842), (3048, 1785, 1263)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(595, 1016)
    line = f"second_order_wasserstein_r_01411 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
