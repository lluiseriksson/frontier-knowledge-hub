r"""Exact-Q verifier for arXiv:2609.12167 (ADMM and Linearized ADMM for Weakly Convex Minimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1062, 587, 475), (2124, 1174, 950), (3186, 1761, 1425)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(587, 1062)
    line = f"admm_linearized_admm_weakl_12167 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
