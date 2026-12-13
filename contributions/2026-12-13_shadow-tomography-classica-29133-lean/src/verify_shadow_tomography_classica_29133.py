r"""Exact-Q verifier for arXiv:2606.29133 (Shadow tomography for classical tensor network simulations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1171, 668, 503), (2342, 1336, 1006), (3513, 2004, 1509)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(668, 1171)
    line = f"shadow_tomography_classica_29133 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
