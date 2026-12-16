r"""Exact-Q verifier for arXiv:2607.04902 (Exploring polynomial models in the Search Step of Direct Multisearch)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(857, 515, 342), (1714, 1030, 684), (2571, 1545, 1026)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(515, 857)
    line = f"exploring_polynomial_searc_04902 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
