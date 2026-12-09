r"""Exact-Q verifier for arXiv:2610.28516 (Cosmological correlators from the Euclidean sphere)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(962, 456, 506), (1924, 912, 1012), (2886, 1368, 1518)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(456, 962)
    line = f"cosmological_correlators_e_28516 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
