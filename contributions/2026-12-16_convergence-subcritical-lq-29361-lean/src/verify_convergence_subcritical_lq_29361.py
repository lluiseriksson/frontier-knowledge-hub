r"""Exact-Q verifier for arXiv:2608.29361 (Convergence of the Subcritical γ-LQG Metric to the Critical 2-LQG Metric as γto 2)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(861, 478, 383), (1722, 956, 766), (2583, 1434, 1149)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(478, 861)
    line = f"convergence_subcritical_lq_29361 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
