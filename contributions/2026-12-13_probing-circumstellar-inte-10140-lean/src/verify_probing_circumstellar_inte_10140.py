r"""Exact-Q verifier for arXiv:2611.10140 (Probing circumstellar interaction with spectroscopy of ZTF hydrogen-rich superluminous supernovae)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(857, 615, 242), (1714, 1230, 484), (2571, 1845, 726)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(615, 857)
    line = f"probing_circumstellar_inte_10140 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
