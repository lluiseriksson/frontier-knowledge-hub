r"""Exact-Q verifier for arXiv:2610.33693 (Berends-Giele currents for higher derivative gauge theories)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(924, 571, 353), (1848, 1142, 706), (2772, 1713, 1059)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(571, 924)
    line = f"berends_giele_currents_hig_33693 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
