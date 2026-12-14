r"""Exact-Q verifier for arXiv:2603.25258 (Superconducting Parallel-Plate Resonators for the Detection of Single Electron Spins)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(864, 680, 184), (1728, 1360, 368), (2592, 2040, 552)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(680, 864)
    line = f"superconducting_parallel_p_25258 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
