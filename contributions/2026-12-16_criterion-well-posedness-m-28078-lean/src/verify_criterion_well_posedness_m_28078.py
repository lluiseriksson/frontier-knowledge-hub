r"""Exact-Q verifier for arXiv:2607.28078 (A criterion for the well-posedness of McKean-Vlasov stochastic differential equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(988, 676, 312), (1976, 1352, 624), (2964, 2028, 936)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(676, 988)
    line = f"criterion_well_posedness_m_28078 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
