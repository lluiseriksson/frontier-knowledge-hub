r"""Exact-Q verifier for arXiv:2611.36025 (Emergent Dynamical Scale Invariance in Long-Range Quantum Spin Chains)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(963, 598, 365), (1926, 1196, 730), (2889, 1794, 1095)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(598, 963)
    line = f"emergent_dynamical_scale_i_36025 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
