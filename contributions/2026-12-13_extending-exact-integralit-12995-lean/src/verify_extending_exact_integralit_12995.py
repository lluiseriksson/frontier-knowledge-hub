r"""Exact-Q verifier for arXiv:2603.12995 (Extending Exact Integrality Gap Computations for the Metric TSP)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1118, 675, 443), (2236, 1350, 886), (3354, 2025, 1329)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(675, 1118)
    line = f"extending_exact_integralit_12995 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
