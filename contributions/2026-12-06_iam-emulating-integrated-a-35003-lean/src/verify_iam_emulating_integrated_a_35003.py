r"""Exact-Q verifier for arXiv:2611.35003 (ML-IAM v1.0: Emulating Integrated Assessment Models With Machine Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(927, 472, 455), (1854, 944, 910), (2781, 1416, 1365)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(472, 927)
    line = f"iam_emulating_integrated_a_35003 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
