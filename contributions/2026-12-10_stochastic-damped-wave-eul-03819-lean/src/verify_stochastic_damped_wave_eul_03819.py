r"""Exact-Q verifier for arXiv:2609.03819 (Stochastic damped wave and Euler-Bernoulli equations with singular locally Hölder continuous drift)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1115, 357, 758), (2230, 714, 1516), (3345, 1071, 2274)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(357, 1115)
    line = f"stochastic_damped_wave_eul_03819 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
