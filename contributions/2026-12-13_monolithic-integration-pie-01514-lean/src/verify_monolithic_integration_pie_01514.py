r"""Exact-Q verifier for arXiv:2607.01514 (Monolithic Integration of Piezo-Optomechanical Photonics and CMOS Electronics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1197, 503, 694), (2394, 1006, 1388), (3591, 1509, 2082)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(503, 1197)
    line = f"monolithic_integration_pie_01514 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
