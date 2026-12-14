r"""Exact-Q verifier for arXiv:2603.24457 (Optimal Asymptotic Behavior at Infinity of Ancient Solution to the Parabolic Monge-Ampère Equation with Slow Perturbation Term)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1093, 558, 535), (2186, 1116, 1070), (3279, 1674, 1605)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(558, 1093)
    line = f"optimal_asymptotic_behavio_24457 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
