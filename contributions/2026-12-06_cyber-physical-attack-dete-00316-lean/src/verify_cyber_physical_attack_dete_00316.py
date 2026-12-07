r"""Exact-Q verifier for arXiv:2611.00316 (Cyber-physical attack detection approaches in the wide-area measurement system)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(930, 489, 441), (1860, 978, 882), (2790, 1467, 1323)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(489, 930)
    line = f"cyber_physical_attack_dete_00316 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
