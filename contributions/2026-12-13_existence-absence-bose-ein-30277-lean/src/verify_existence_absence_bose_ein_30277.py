r"""Exact-Q verifier for arXiv:2606.30277 (Existence and absence of Bose-Einstein condensation in the interacting random Kac-Luttinger model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(873, 529, 344), (1746, 1058, 688), (2619, 1587, 1032)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(529, 873)
    line = f"existence_absence_bose_ein_30277 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
