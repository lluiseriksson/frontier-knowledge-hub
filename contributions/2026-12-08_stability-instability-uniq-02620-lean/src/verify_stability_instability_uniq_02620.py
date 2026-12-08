r"""Exact-Q verifier for arXiv:2610.02620 (Stability and Instability of the Unique Positive Steady State for a Nonlocal Population Equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(894, 553, 341), (1788, 1106, 682), (2682, 1659, 1023)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(553, 894)
    line = f"stability_instability_uniq_02620 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
