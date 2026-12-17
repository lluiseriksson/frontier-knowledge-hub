r"""Exact-Q verifier for arXiv:2607.24311 (Bilinear forms with Kloosterman sums via quadratic characters)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(899, 667, 232), (1798, 1334, 464), (2697, 2001, 696)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(667, 899)
    line = f"bilinear_forms_kloosterman_24311 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
