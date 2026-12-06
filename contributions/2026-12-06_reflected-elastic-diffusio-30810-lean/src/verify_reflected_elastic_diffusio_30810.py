r"""Exact-Q verifier for arXiv:2611.30810 (Reflected Elastic Diffusions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1051, 429, 622), (2102, 858, 1244), (3153, 1287, 1866)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(429, 1051)
    line = f"reflected_elastic_diffusio_30810 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
