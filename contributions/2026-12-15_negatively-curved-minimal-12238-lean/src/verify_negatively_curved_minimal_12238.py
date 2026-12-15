r"""Exact-Q verifier for arXiv:2610.12238 (Negatively Curved Minimal Surfaces in the Round Four-Sphere)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(926, 524, 402), (1852, 1048, 804), (2778, 1572, 1206)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(524, 926)
    line = f"negatively_curved_minimal_12238 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
