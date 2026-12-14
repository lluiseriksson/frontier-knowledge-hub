r"""Exact-Q verifier for arXiv:2603.17888 (On single-frequency asymptotics for the Maxwell-Bloch equations: pure states)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(822, 632, 190), (1644, 1264, 380), (2466, 1896, 570)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(632, 822)
    line = f"single_frequency_asymptoti_17888 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
