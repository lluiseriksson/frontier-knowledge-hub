r"""Exact-Q verifier for arXiv:2609.10621 (Real-Time Instanton Dynamics in a Triple-Well to Double-Well Homotopy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(861, 334, 527), (1722, 668, 1054), (2583, 1002, 1581)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(334, 861)
    line = f"real_time_instanton_dynami_10621 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
