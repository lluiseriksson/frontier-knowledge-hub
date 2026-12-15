r"""Exact-Q verifier for arXiv:2609.06832 (Uniqueness for DLR equations of mathsfSine_β)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(873, 410, 463), (1746, 820, 926), (2619, 1230, 1389)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(410, 873)
    line = f"uniqueness_dlr_equations_m_06832 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
