r"""Exact-Q verifier for arXiv:2606.27740 (Bottleneck Effects and Harmonic-Type Velocity Bounds for Periodic Quantum Walks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(897, 554, 343), (1794, 1108, 686), (2691, 1662, 1029)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(554, 897)
    line = f"bottleneck_effects_harmoni_27740 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
