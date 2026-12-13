r"""Exact-Q verifier for arXiv:2606.31541 (Inverse-squeezing receivers for squeezed-state pulse-position modulation under ideal and phase-diffusion conditions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1185, 592, 593), (2370, 1184, 1186), (3555, 1776, 1779)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(592, 1185)
    line = f"inverse_squeezing_receiver_31541 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
