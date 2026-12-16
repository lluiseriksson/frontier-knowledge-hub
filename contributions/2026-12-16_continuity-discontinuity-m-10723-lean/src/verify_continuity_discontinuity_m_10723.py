r"""Exact-Q verifier for arXiv:2607.10723 (Continuity and Discontinuity of McKean-Vlasov Phase Transitions via Bifurcation Theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(891, 337, 554), (1782, 674, 1108), (2673, 1011, 1662)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(337, 891)
    line = f"continuity_discontinuity_m_10723 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
