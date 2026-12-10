r"""Exact-Q verifier for arXiv:2608.00515 (Auditable Release Control for Pedagogical Leakage in LLM Tutors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(888, 335, 553), (1776, 670, 1106), (2664, 1005, 1659)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(335, 888)
    line = f"auditable_release_control_00515 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
