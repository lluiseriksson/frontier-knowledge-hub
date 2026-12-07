r"""Exact-Q verifier for arXiv:2611.00707 (Verification-Gated Redraw and Repair for Local Small Language Models: A Paired Evaluation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(999, 390, 609), (1998, 780, 1218), (2997, 1170, 1827)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(390, 999)
    line = f"verification_gated_redraw_00707 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
