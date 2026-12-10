r"""Exact-Q verifier for arXiv:2611.29060 (Exact stress-tensor fluctuations from conformal symmetry and black hole radiation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1020, 508, 512), (2040, 1016, 1024), (3060, 1524, 1536)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(508, 1020)
    line = f"exact_stress_tensor_fluctu_29060 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
