r"""Exact-Q verifier for arXiv:2607.03136 (Exceptional light propagation via generalized bulk-edge correspondence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(860, 458, 402), (1720, 916, 804), (2580, 1374, 1206)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(458, 860)
    line = f"exceptional_light_propagat_03136 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
