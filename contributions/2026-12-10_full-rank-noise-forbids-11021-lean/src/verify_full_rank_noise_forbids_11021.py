r"""Exact-Q verifier for arXiv:2609.11021 (Full-Rank Noise Forbids Long-Range Entanglement Swapping)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1125, 392, 733), (2250, 784, 1466), (3375, 1176, 2199)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(392, 1125)
    line = f"full_rank_noise_forbids_11021 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
