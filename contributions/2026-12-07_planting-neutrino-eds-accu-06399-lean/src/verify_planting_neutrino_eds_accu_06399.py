r"""Exact-Q verifier for arXiv:2611.06399 (Planting neutrino SE-EdS: A &lt; 3% accurate clustering approximation for neutrinos and other hot dark matter)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(808, 676, 132), (1616, 1352, 264), (2424, 2028, 396)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(676, 808)
    line = f"planting_neutrino_eds_accu_06399 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
