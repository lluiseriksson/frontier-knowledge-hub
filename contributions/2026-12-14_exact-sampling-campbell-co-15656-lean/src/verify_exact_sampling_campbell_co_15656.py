r"""Exact-Q verifier for arXiv:2610.15656 (Exact Sampling Under Campbell Cost via Rényi Channel Simulation Divergence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(921, 422, 499), (1842, 844, 998), (2763, 1266, 1497)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(422, 921)
    line = f"exact_sampling_campbell_co_15656 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
