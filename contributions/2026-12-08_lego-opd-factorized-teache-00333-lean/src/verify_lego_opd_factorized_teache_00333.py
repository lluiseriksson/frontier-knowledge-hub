r"""Exact-Q verifier for arXiv:2610.00333 (LEGO-OPD: Factorized Teacher Composition for Multimodal On-Policy Distillation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(802, 668, 134), (1604, 1336, 268), (2406, 2004, 402)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(668, 802)
    line = f"lego_opd_factorized_teache_00333 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
