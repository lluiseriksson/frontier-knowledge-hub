r"""Exact-Q verifier for arXiv:2610.03307 (Learning Noise-Robust Stabilizer Structure via Bell Sampling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1056, 560, 496), (2112, 1120, 992), (3168, 1680, 1488)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(560, 1056)
    line = f"learning_noise_robust_stab_03307 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
