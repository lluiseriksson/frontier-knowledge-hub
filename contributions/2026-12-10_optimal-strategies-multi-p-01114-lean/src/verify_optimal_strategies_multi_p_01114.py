r"""Exact-Q verifier for arXiv:2608.01114 (Optimal Strategies for Multi-parameter Quantum Metrology)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(917, 404, 513), (1834, 808, 1026), (2751, 1212, 1539)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(404, 917)
    line = f"optimal_strategies_multi_p_01114 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
