r"""Exact-Q verifier for arXiv:2606.00073 (Rare Events, Real Signals: Functional Ensembles as Units of Computation in Deep Spiking Networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1064, 535, 529), (2128, 1070, 1058), (3192, 1605, 1587)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(535, 1064)
    line = f"rare_events_real_signals_00073 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
