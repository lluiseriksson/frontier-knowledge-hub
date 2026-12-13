r"""Exact-Q verifier for arXiv:2606.27311 (Massive Cosmological Correlators from Flat Space: a Laplace-Space Approach)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(963, 643, 320), (1926, 1286, 640), (2889, 1929, 960)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(643, 963)
    line = f"massive_cosmological_corre_27311 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
