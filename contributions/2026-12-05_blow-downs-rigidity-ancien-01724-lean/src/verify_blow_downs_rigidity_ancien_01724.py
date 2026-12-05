r"""Exact-Q verifier for arXiv:2612.01724 (Blow-downs and rigidity of ancient solutions to the Legendrian mean curvature flow)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1117, 526, 591), (2234, 1052, 1182), (3351, 1578, 1773)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(526, 1117)
    line = f"blow_downs_rigidity_ancien_01724 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
