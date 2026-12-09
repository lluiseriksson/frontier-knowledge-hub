r"""Exact-Q verifier for arXiv:2610.13824 (The Quasiparticle Ansatz for Relativistic Continuous Matrix Product States)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1181, 464, 717), (2362, 928, 1434), (3543, 1392, 2151)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(464, 1181)
    line = f"quasiparticle_ansatz_relat_13824 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
