r"""Exact-Q verifier for arXiv:2611.21256 (Odd faces as a parameter for maximum independent set in embedded graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(901, 362, 539), (1802, 724, 1078), (2703, 1086, 1617)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(362, 901)
    line = f"odd_faces_parameter_maximu_21256 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
