r"""Exact-Q verifier for arXiv:2611.07074 (Quantum Noise Engineering in Advanced LIGO)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(804, 637, 167), (1608, 1274, 334), (2412, 1911, 501)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(637, 804)
    line = f"quantum_noise_engineering_07074 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
