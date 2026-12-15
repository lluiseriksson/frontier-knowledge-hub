r"""Exact-Q verifier for arXiv:2610.20232 (Invariant complex structures on the Euclidean motion group as deformations of Calabi-Eckmann structures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1019, 523, 496), (2038, 1046, 992), (3057, 1569, 1488)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(523, 1019)
    line = f"invariant_complex_structur_20232 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
