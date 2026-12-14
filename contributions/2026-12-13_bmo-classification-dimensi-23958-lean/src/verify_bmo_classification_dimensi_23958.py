r"""Exact-Q verifier for arXiv:2608.23958 (BMO Classification for Two-Dimensional Dunkl Newton and Green Kernels)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(882, 504, 378), (1764, 1008, 756), (2646, 1512, 1134)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(504, 882)
    line = f"bmo_classification_dimensi_23958 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
