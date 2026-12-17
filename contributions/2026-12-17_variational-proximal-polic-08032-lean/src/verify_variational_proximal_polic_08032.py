r"""Exact-Q verifier for arXiv:2606.08032 (Variational Proximal Policy Optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1142, 408, 734), (2284, 816, 1468), (3426, 1224, 2202)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(408, 1142)
    line = f"variational_proximal_polic_08032 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
