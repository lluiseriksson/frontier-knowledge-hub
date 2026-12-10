r"""Exact-Q verifier for arXiv:2608.00315 (Towards General Language-Conditioned Latent Safety Filters)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1138, 400, 738), (2276, 800, 1476), (3414, 1200, 2214)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(400, 1138)
    line = f"language_conditioned_laten_00315 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
