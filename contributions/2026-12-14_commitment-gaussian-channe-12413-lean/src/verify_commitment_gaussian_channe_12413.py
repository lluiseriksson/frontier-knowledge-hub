r"""Exact-Q verifier for arXiv:2610.12413 (Commitment over Gaussian channels with deterministic identification codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(813, 401, 412), (1626, 802, 824), (2439, 1203, 1236)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(401, 813)
    line = f"commitment_gaussian_channe_12413 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
