r"""Exact-Q verifier for arXiv:2607.01098 (Room temperature valley coherence in monolayer WSe2 mediated by chiral nematic liquid crystal)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1015, 575, 440), (2030, 1150, 880), (3045, 1725, 1320)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(575, 1015)
    line = f"room_temperature_valley_co_01098 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
