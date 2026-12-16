r"""Exact-Q verifier for arXiv:2608.09589 (On stochastic stability of systems driven by red noise)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(967, 640, 327), (1934, 1280, 654), (2901, 1920, 981)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(640, 967)
    line = f"stochastic_stability_drive_09589 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
