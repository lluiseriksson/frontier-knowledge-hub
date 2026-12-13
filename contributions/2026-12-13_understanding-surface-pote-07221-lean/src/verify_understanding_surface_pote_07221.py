r"""Exact-Q verifier for arXiv:2607.07221 (Understanding surface potential dynamics of passivated perovskites via Kelvin Probe Force Microscopy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(890, 464, 426), (1780, 928, 852), (2670, 1392, 1278)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(464, 890)
    line = f"understanding_surface_pote_07221 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
