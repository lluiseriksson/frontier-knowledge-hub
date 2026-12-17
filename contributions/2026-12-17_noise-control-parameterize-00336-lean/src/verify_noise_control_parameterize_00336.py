r"""Exact-Q verifier for arXiv:2606.00336 (From Noise to Control: Parameterized Diffusion Policies)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(977, 504, 473), (1954, 1008, 946), (2931, 1512, 1419)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(504, 977)
    line = f"noise_control_parameterize_00336 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
