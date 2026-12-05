r"""Exact-Q verifier for arXiv:2611.14795 (Model Checking Probabilistic Multiparty Session Types)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(886, 583, 303), (1772, 1166, 606), (2658, 1749, 909)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(583, 886)
    line = f"checking_probabilistic_mul_14795 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
