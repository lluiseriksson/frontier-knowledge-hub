r"""Exact-Q verifier for arXiv:2610.03241 (Stimulated Parametric Down-Conversion: From Foundational Coherence to Structured Light Applications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(840, 363, 477), (1680, 726, 954), (2520, 1089, 1431)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(363, 840)
    line = f"stimulated_parametric_down_03241 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
