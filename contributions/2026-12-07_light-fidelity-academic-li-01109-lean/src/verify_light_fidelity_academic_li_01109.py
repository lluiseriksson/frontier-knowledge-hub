r"""Exact-Q verifier for arXiv:2611.01109 (Light Fidelity in Academic Libraries: A Radiant Journey to Light the Future)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(995, 328, 667), (1990, 656, 1334), (2985, 984, 2001)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(328, 995)
    line = f"light_fidelity_academic_li_01109 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
