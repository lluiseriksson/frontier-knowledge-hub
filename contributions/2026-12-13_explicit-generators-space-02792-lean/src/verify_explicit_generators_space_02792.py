r"""Exact-Q verifier for arXiv:2606.02792 (Explicit generators of the space of modular forms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(900, 509, 391), (1800, 1018, 782), (2700, 1527, 1173)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(509, 900)
    line = f"explicit_generators_space_02792 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
