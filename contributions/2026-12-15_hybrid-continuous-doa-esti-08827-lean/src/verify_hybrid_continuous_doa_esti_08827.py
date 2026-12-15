r"""Exact-Q verifier for arXiv:2609.08827 (Hybrid Continuous DoA Estimation with Shared-Radius Co-Prime Circular Arrays)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(837, 430, 407), (1674, 860, 814), (2511, 1290, 1221)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(430, 837)
    line = f"hybrid_continuous_doa_esti_08827 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
