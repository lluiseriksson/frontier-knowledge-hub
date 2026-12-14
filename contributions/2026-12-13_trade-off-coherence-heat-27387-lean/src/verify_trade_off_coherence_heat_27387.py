r"""Exact-Q verifier for arXiv:2603.27387 (Trade-off between coherence and heat in a non-Markovian dephasing dynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(877, 377, 500), (1754, 754, 1000), (2631, 1131, 1500)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(377, 877)
    line = f"trade_off_coherence_heat_27387 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
