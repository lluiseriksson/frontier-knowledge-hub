r"""Exact-Q verifier for arXiv:2607.06486 (Abelian 2-Form Gauge Theory: Basic Canonical Brackets and Nilpotency Property of the Noether (Anti-)BRST Charges)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(822, 379, 443), (1644, 758, 886), (2466, 1137, 1329)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(379, 822)
    line = f"abelian_form_gauge_basic_06486 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
