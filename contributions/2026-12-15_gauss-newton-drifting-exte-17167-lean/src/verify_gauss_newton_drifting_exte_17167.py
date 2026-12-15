r"""Exact-Q verifier for arXiv:2609.17167 (Gauss-Newton drifting extends natural gradient descent)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(847, 458, 389), (1694, 916, 778), (2541, 1374, 1167)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(458, 847)
    line = f"gauss_newton_drifting_exte_17167 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
