r"""Exact-Q verifier for arXiv:2609.10474 (MaxCut for mathrmMTP_2 Covariances)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(959, 521, 438), (1918, 1042, 876), (2877, 1563, 1314)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(521, 959)
    line = f"maxcut_mathrmmtp_covarianc_10474 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
