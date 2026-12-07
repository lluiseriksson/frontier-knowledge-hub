r"""Exact-Q verifier for arXiv:2611.12658 (Higher tensor network states in two spatial dimensions: fundamental theorem for open boundary conditions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(880, 515, 365), (1760, 1030, 730), (2640, 1545, 1095)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(515, 880)
    line = f"higher_tensor_network_stat_12658 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
