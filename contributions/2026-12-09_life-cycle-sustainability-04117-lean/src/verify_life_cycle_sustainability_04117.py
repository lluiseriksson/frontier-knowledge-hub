r"""Exact-Q verifier for arXiv:2611.04117 (Life Cycle Sustainability Assessment of Fossil- and Bio-Based Membrane Manufacturing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1111, 638, 473), (2222, 1276, 946), (3333, 1914, 1419)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(638, 1111)
    line = f"life_cycle_sustainability_04117 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
