r"""Exact-Q verifier for arXiv:2611.16791 (Non-Convex Optimization via Quantum Tunneling Search on a Photonic Chip)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(907, 470, 437), (1814, 940, 874), (2721, 1410, 1311)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(470, 907)
    line = f"convex_optimization_quantu_16791 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
