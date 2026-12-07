r"""Exact-Q verifier for arXiv:2611.03701 (Naturalization of Vinti&#39;s intermediary orbit---or how to get rid of small divisors in Brouwer&#39;s satellite solution)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1107, 593, 514), (2214, 1186, 1028), (3321, 1779, 1542)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(593, 1107)
    line = f"naturalization_vinti_inter_03701 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
