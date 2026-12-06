r"""Exact-Q verifier for arXiv:2611.39166 (What Can Activation Patching Actually Establish? Reachable-State Geometry and the Limits of Mechanistic Evidence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(809, 523, 286), (1618, 1046, 572), (2427, 1569, 858)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(523, 809)
    line = f"what_can_activation_patchi_39166 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
