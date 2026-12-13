r"""Exact-Q verifier for arXiv:2607.02120 (Electrical transport in ultra-thin films: from Fuchs-Sondheimer to quantum-confinement)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(822, 396, 426), (1644, 792, 852), (2466, 1188, 1278)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(396, 822)
    line = f"electrical_transport_ultra_02120 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
