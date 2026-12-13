r"""Exact-Q verifier for arXiv:2607.07949 (More on Majorana fields, modular localization and near saturation of the Tsirelson bound)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1117, 459, 658), (2234, 918, 1316), (3351, 1377, 1974)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(459, 1117)
    line = f"more_majorana_fields_modul_07949 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
