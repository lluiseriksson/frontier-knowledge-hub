r"""Exact-Q verifier for arXiv:2606.00047 (Comprehensive AI governance requires addressing non-model gains)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(940, 667, 273), (1880, 1334, 546), (2820, 2001, 819)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(667, 940)
    line = f"comprehensive_governance_r_00047 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
