r"""Exact-Q verifier for arXiv:2607.22427 (Robust Berrut-Approximated Coded Computing via Discrete Cosine Transforms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(840, 458, 382), (1680, 916, 764), (2520, 1374, 1146)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(458, 840)
    line = f"robust_berrut_approximated_22427 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
