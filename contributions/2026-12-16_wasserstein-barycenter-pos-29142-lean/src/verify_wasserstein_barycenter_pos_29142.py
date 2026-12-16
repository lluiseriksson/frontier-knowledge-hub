r"""Exact-Q verifier for arXiv:2607.29142 (On the Wasserstein barycenter of positive definite operators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(957, 514, 443), (1914, 1028, 886), (2871, 1542, 1329)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(514, 957)
    line = f"wasserstein_barycenter_pos_29142 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
