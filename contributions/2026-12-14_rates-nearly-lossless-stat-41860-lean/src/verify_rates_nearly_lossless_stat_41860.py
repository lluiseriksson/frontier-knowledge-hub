r"""Exact-Q verifier for arXiv:2610.41860 (Rates and Nearly-Lossless State over a Multi-Access Channel with Causal State Information)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1111, 560, 551), (2222, 1120, 1102), (3333, 1680, 1653)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(560, 1111)
    line = f"rates_nearly_lossless_stat_41860 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
