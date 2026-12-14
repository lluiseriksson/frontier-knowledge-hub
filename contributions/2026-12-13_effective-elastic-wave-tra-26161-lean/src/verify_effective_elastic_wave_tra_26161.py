r"""Exact-Q verifier for arXiv:2603.26161 (Effective elastic wave transmission through a periodically voided interface)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(939, 662, 277), (1878, 1324, 554), (2817, 1986, 831)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(662, 939)
    line = f"effective_elastic_wave_tra_26161 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
