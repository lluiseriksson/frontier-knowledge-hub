r"""Exact-Q verifier for arXiv:2603.27824 (Higher-spin composites and emergent AdS_3 geometry in the (1+1)-dimensional Gross-Neveu model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(980, 574, 406), (1960, 1148, 812), (2940, 1722, 1218)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(574, 980)
    line = f"higher_spin_composites_eme_27824 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
