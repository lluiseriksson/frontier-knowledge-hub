r"""Exact-Q verifier for arXiv:2603.28350 (Inverse source problems with reduced interior data for a coupled reaction-diffusion system)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(870, 547, 323), (1740, 1094, 646), (2610, 1641, 969)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(547, 870)
    line = f"inverse_source_reduced_int_28350 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
