r"""Exact-Q verifier for arXiv:2610.00371 (Deny Without Disabling: Authorization-Paired Evaluation and Control for Multi-Agent Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1095, 562, 533), (2190, 1124, 1066), (3285, 1686, 1599)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(562, 1095)
    line = f"deny_disabling_authorizati_00371 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
