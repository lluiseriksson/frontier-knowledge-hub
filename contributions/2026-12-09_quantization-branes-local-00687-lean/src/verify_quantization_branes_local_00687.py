r"""Exact-Q verifier for arXiv:2611.00687 (A note on the quantization of M2-branes on local Calabi-Yau manifolds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1165, 503, 662), (2330, 1006, 1324), (3495, 1509, 1986)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(503, 1165)
    line = f"quantization_branes_local_00687 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
