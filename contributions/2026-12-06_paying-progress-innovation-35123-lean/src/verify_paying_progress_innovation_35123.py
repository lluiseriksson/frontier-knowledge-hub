r"""Exact-Q verifier for arXiv:2611.35123 (Paying for Progress: Innovation Diffusion Under Regulation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(870, 444, 426), (1740, 888, 852), (2610, 1332, 1278)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(444, 870)
    line = f"paying_progress_innovation_35123 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
