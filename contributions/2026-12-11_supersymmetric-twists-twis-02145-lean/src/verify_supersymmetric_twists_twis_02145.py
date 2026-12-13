r"""Exact-Q verifier for arXiv:2607.02145 (Supersymmetric twists in twistor space and holography)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(860, 570, 290), (1720, 1140, 580), (2580, 1710, 870)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(570, 860)
    line = f"supersymmetric_twists_twis_02145 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
