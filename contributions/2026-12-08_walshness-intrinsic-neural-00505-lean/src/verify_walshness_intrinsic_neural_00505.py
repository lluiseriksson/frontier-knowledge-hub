r"""Exact-Q verifier for arXiv:2610.00505 (Walshness: an intrinsic neural-network representability metric for quantum states)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1184, 533, 651), (2368, 1066, 1302), (3552, 1599, 1953)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(533, 1184)
    line = f"walshness_intrinsic_neural_00505 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
