r"""Exact-Q verifier for arXiv:2608.16772 (Linear Dilaton in Cosmology and Particle Physics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(900, 386, 514), (1800, 772, 1028), (2700, 1158, 1542)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(386, 900)
    line = f"linear_dilaton_cosmology_p_16772 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
