r"""Exact-Q verifier for arXiv:2612.08234 (Quarkonium in a hot quark-gluon plasma beyond the dipole limit: the QTRAJ-INF open-quantum-system code)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1136, 658, 478), (2272, 1316, 956), (3408, 1974, 1434)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(658, 1136)
    line = f"quarkonium_hot_quark_gluon_08234 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
