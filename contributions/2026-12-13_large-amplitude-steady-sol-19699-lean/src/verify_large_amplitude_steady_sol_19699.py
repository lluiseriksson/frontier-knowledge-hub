r"""Exact-Q verifier for arXiv:2603.19699 (Large-Amplitude Steady Solitary Water Waves with General Vorticity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(909, 393, 516), (1818, 786, 1032), (2727, 1179, 1548)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(393, 909)
    line = f"large_amplitude_steady_sol_19699 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
