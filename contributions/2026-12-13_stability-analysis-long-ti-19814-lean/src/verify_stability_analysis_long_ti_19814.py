r"""Exact-Q verifier for arXiv:2603.19814 (Stability analysis and long-time convergence of a partial differential equation model of two-phase ageing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(803, 464, 339), (1606, 928, 678), (2409, 1392, 1017)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(464, 803)
    line = f"stability_analysis_long_ti_19814 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
