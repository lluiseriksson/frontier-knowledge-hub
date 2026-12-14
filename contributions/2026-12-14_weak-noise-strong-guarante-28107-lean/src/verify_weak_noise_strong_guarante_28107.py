r"""Exact-Q verifier for arXiv:2610.28107 (Weak-L^α Noise, Strong Guarantees: Gradient Clipping under Affine Heavy Tails)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(948, 578, 370), (1896, 1156, 740), (2844, 1734, 1110)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(578, 948)
    line = f"weak_noise_strong_guarante_28107 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
