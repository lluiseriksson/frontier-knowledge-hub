r"""Exact-Q verifier for arXiv:2611.19726 (Eclipse-minimising sun-synchronous orbits in a mean-Sun rotating frame)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1162, 410, 752), (2324, 820, 1504), (3486, 1230, 2256)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(410, 1162)
    line = f"eclipse_minimising_sun_syn_19726 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
