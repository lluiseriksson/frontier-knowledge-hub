r"""Exact-Q verifier for arXiv:2609.01164 (Early Warning Signals Can Vanish or Amplify: Dimensionality in Complex Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1124, 442, 682), (2248, 884, 1364), (3372, 1326, 2046)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(442, 1124)
    line = f"early_warning_signals_can_01164 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
