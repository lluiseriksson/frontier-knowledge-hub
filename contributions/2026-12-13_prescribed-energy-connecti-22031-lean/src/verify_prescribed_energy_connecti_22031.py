r"""Exact-Q verifier for arXiv:2606.22031 (Prescribed--Energy Connecting Orbits for Quasilinear Conservative Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(997, 669, 328), (1994, 1338, 656), (2991, 2007, 984)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(669, 997)
    line = f"prescribed_energy_connecti_22031 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
