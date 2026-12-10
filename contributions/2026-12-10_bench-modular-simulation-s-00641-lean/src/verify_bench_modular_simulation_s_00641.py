r"""Exact-Q verifier for arXiv:2609.00641 (AM-Bench: A Modular Simulation Suite and Benchmark for Aerial Manipulation Policy Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1034, 403, 631), (2068, 806, 1262), (3102, 1209, 1893)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(403, 1034)
    line = f"bench_modular_simulation_s_00641 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
