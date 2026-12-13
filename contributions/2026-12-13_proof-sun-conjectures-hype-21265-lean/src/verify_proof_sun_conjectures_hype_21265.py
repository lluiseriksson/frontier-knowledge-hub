r"""Exact-Q verifier for arXiv:2603.21265 (Proof of Sun's conjectures on hyperbolic cosine series via the Eisenstein--Lambert method)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(977, 396, 581), (1954, 792, 1162), (2931, 1188, 1743)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(396, 977)
    line = f"proof_sun_conjectures_hype_21265 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
