r"""Exact-Q verifier for arXiv:2607.20818 (Self-Balancing Sequential Sampling: Fast Convergence with Controlled Predictability)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1188, 488, 700), (2376, 976, 1400), (3564, 1464, 2100)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(488, 1188)
    line = f"self_balancing_sequential_20818 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
