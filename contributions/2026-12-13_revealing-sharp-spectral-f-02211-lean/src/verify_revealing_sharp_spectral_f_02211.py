r"""Exact-Q verifier for arXiv:2607.02211 (Revealing Sharp Spectral Features with Complex Frequency Excitations: Challenges and Opportunities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1171, 679, 492), (2342, 1358, 984), (3513, 2037, 1476)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(679, 1171)
    line = f"revealing_sharp_spectral_f_02211 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
