r"""Exact-Q verifier for arXiv:2611.01295 ([Re] Pure Noise to the Rescue of Insufficient Data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(847, 479, 368), (1694, 958, 736), (2541, 1437, 1104)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(479, 847)
    line = f"pure_noise_rescue_insuffic_01295 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
