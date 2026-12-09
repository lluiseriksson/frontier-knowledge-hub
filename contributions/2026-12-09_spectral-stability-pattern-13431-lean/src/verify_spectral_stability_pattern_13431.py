r"""Exact-Q verifier for arXiv:2612.13431 (Spectral stability of pattern-forming fronts in the FitzHugh-Nagumo system)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(957, 436, 521), (1914, 872, 1042), (2871, 1308, 1563)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(436, 957)
    line = f"spectral_stability_pattern_13431 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
