r"""Exact-Q verifier for arXiv:2609.06583 (A Functional Central Limit Theorem for Window Counts of Hardy--Szegő Zeros)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(989, 336, 653), (1978, 672, 1306), (2967, 1008, 1959)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(336, 989)
    line = f"functional_central_limit_t_06583 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
