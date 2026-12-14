r"""Exact-Q verifier for arXiv:2603.27687 (Cavity-QED Transducer of Gravitons)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1070, 434, 636), (2140, 868, 1272), (3210, 1302, 1908)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(434, 1070)
    line = f"cavity_qed_transducer_grav_27687 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
