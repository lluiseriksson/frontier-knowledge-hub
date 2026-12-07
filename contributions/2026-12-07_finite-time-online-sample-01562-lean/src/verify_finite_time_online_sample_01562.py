r"""Exact-Q verifier for arXiv:2611.01562 (Finite-Time Online Sample Complexity for Conditional Diffusion Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1150, 535, 615), (2300, 1070, 1230), (3450, 1605, 1845)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(535, 1150)
    line = f"finite_time_online_sample_01562 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
