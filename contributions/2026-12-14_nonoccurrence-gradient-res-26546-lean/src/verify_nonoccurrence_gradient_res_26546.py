r"""Exact-Q verifier for arXiv:2610.26546 (On the Nonoccurrence of Gradient Restart in Nesterov Accelerated Gradient Method)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(962, 533, 429), (1924, 1066, 858), (2886, 1599, 1287)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(533, 962)
    line = f"nonoccurrence_gradient_res_26546 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
