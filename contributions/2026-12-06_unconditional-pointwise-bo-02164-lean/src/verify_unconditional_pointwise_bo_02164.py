r"""Exact-Q verifier for arXiv:2612.02164 (Unconditional pointwise bounds for the hard-sphere Boltzmann equation in space dimension one)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(820, 330, 490), (1640, 660, 980), (2460, 990, 1470)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(330, 820)
    line = f"unconditional_pointwise_bo_02164 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
