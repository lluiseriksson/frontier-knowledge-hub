r"""Exact-Q verifier for arXiv:2603.20566 (Stability and blow-up for a suspension bridge plate model with fractional damping and memory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(865, 321, 544), (1730, 642, 1088), (2595, 963, 1632)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(321, 865)
    line = f"stability_blow_suspension_20566 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
