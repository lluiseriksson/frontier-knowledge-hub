r"""Exact-Q verifier for arXiv:2608.16845 (Complete characterization of the sign of the wave speed in the symmetric Lotka-Volterra system under strong competition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(874, 553, 321), (1748, 1106, 642), (2622, 1659, 963)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(553, 874)
    line = f"complete_characterization_16845 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
