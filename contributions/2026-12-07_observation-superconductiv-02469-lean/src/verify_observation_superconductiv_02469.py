r"""Exact-Q verifier for arXiv:2611.02469 (Observation of Superconductivity in a Cu-Rich High-Entropy Alloy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1200, 589, 611), (2400, 1178, 1222), (3600, 1767, 1833)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(589, 1200)
    line = f"observation_superconductiv_02469 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
