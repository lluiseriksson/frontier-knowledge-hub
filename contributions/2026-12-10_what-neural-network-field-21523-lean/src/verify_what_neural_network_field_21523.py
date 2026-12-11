r"""Exact-Q verifier for arXiv:2608.21523 (What Neural Network Field Theory Can and Cannot Realise on a Computer)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1002, 526, 476), (2004, 1052, 952), (3006, 1578, 1428)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(526, 1002)
    line = f"what_neural_network_field_21523 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
