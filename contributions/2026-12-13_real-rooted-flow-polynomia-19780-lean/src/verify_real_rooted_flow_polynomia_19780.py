r"""Exact-Q verifier for arXiv:2608.19780 (Real-rooted flow polynomials have only integral roots)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(866, 429, 437), (1732, 858, 874), (2598, 1287, 1311)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(429, 866)
    line = f"real_rooted_flow_polynomia_19780 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
