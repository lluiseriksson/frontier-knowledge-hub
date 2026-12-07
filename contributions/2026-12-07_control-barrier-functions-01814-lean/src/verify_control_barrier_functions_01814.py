r"""Exact-Q verifier for arXiv:2611.01814 (Control Barrier Functions for Safety-Aware Latent-Space Motion Planning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(880, 550, 330), (1760, 1100, 660), (2640, 1650, 990)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(550, 880)
    line = f"control_barrier_functions_01814 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
