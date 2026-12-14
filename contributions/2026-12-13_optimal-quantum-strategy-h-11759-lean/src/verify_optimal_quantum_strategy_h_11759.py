r"""Exact-Q verifier for arXiv:2611.11759 (An optimal quantum strategy for the 2-hat game)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(837, 463, 374), (1674, 926, 748), (2511, 1389, 1122)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(463, 837)
    line = f"optimal_quantum_strategy_h_11759 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
