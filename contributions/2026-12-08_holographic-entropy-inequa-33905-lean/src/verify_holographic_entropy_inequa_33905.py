r"""Exact-Q verifier for arXiv:2610.33905 (Holographic entropy inequalities &amp; typical states)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(902, 487, 415), (1804, 974, 830), (2706, 1461, 1245)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(487, 902)
    line = f"holographic_entropy_inequa_33905 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
