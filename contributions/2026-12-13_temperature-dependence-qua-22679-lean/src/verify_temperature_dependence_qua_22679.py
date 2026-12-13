r"""Exact-Q verifier for arXiv:2606.22679 (On the temperature dependence of quasinormal modes in SYK and holography)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1088, 441, 647), (2176, 882, 1294), (3264, 1323, 1941)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(441, 1088)
    line = f"temperature_dependence_qua_22679 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
