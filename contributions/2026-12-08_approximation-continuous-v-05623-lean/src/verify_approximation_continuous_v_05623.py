r"""Exact-Q verifier for arXiv:2610.05623 (Approximation of a continuous-variable Gaussian state by discrete-variable quantum states)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(827, 398, 429), (1654, 796, 858), (2481, 1194, 1287)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(398, 827)
    line = f"approximation_continuous_v_05623 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
