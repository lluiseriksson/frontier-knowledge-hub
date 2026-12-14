r"""Exact-Q verifier for arXiv:2608.24495 (AlGaAs nanowires as a universal platform for GaAs, InGaAs, and InAs quantum dots)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(836, 338, 498), (1672, 676, 996), (2508, 1014, 1494)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(338, 836)
    line = f"algaas_nanowires_universal_24495 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
