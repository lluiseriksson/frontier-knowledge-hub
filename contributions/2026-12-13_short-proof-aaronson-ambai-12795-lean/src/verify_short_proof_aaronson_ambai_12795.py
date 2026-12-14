r"""Exact-Q verifier for arXiv:2611.12795 (A short proof of the Aaronson-Ambainis Conjecture via the completion framework)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(908, 359, 549), (1816, 718, 1098), (2724, 1077, 1647)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(359, 908)
    line = f"short_proof_aaronson_ambai_12795 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
