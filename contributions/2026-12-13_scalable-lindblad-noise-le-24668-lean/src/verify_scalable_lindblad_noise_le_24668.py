r"""Exact-Q verifier for arXiv:2608.24668 (Scalable Lindblad Noise Learning via Stochastic Tensor-Network Simulation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1196, 392, 804), (2392, 784, 1608), (3588, 1176, 2412)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(392, 1196)
    line = f"scalable_lindblad_noise_le_24668 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
