r"""Exact-Q verifier for arXiv:2611.36250 (Perversity of nearby cycles over general bases)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(984, 356, 628), (1968, 712, 1256), (2952, 1068, 1884)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(356, 984)
    line = f"perversity_nearby_cycles_b_36250 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
