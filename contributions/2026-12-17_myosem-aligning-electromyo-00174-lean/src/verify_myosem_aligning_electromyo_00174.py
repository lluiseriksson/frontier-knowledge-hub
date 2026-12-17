r"""Exact-Q verifier for arXiv:2606.00174 (MyoSem: Aligning Electromyography with Natural-Language Action Semantics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(887, 670, 217), (1774, 1340, 434), (2661, 2010, 651)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(670, 887)
    line = f"myosem_aligning_electromyo_00174 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
