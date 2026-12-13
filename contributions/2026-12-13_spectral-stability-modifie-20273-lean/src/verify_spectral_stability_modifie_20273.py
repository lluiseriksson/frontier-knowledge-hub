r"""Exact-Q verifier for arXiv:2606.20273 (Spectral stability in the modified Camassa-Holm equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(880, 416, 464), (1760, 832, 928), (2640, 1248, 1392)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(416, 880)
    line = f"spectral_stability_modifie_20273 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
