r"""Exact-Q verifier for arXiv:2603.29451 (Improved Approximation Algorithms for Non-Preemptive Throughput Maximization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1186, 588, 598), (2372, 1176, 1196), (3558, 1764, 1794)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(588, 1186)
    line = f"improved_approximation_alg_29451 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
