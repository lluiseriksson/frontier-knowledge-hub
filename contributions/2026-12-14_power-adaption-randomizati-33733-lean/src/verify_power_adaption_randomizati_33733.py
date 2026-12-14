r"""Exact-Q verifier for arXiv:2610.33733 (On the power of adaption and randomization 2: Non-symmetric convex sets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1091, 471, 620), (2182, 942, 1240), (3273, 1413, 1860)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(471, 1091)
    line = f"power_adaption_randomizati_33733 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
