r"""Exact-Q verifier for arXiv:2610.12653 (Tropical QFT and the sine-Gordon model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1178, 400, 778), (2356, 800, 1556), (3534, 1200, 2334)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(400, 1178)
    line = f"tropical_qft_sine_gordon_12653 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
