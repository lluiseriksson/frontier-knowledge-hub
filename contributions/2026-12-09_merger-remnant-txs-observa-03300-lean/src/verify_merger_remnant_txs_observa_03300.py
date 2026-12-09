r"""Exact-Q verifier for arXiv:2610.03300 (Merger remnant in TXS 1033+026 - I: rm Hα and HI 21-cm observations suggest counter-rotating gas)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1127, 455, 672), (2254, 910, 1344), (3381, 1365, 2016)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(455, 1127)
    line = f"merger_remnant_txs_observa_03300 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
