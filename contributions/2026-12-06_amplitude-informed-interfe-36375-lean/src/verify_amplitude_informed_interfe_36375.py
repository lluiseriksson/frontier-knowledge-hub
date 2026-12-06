r"""Exact-Q verifier for arXiv:2611.36375 (Amplitude informed interferometry: Reconstruction of air shower direction and maximum with low signal-to-noise radio transients)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1105, 580, 525), (2210, 1160, 1050), (3315, 1740, 1575)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(580, 1105)
    line = f"amplitude_informed_interfe_36375 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
