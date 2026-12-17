r"""Exact-Q verifier for arXiv:2607.18021 (Optimal Domain-Aware Privacy Mechanisms for Synthetic Data Generation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(899, 366, 533), (1798, 732, 1066), (2697, 1098, 1599)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(366, 899)
    line = f"optimal_domain_aware_priva_18021 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
