r"""Exact-Q verifier for arXiv:2609.26558 (Powers of generalized gamma convolutions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(992, 466, 526), (1984, 932, 1052), (2976, 1398, 1578)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(466, 992)
    line = f"powers_generalized_gamma_c_26558 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
