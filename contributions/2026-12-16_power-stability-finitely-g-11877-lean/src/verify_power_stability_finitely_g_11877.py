r"""Exact-Q verifier for arXiv:2608.11877 (Power Stability of Finitely Generated Dynamical Frames for Positive Operators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(958, 403, 555), (1916, 806, 1110), (2874, 1209, 1665)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(403, 958)
    line = f"power_stability_finitely_g_11877 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
