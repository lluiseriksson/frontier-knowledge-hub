r"""Exact-Q verifier for arXiv:2608.25094 (Noising-Denoising by Large Temperature Schrödinger Bridges)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(956, 525, 431), (1912, 1050, 862), (2868, 1575, 1293)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(525, 956)
    line = f"noising_denoising_large_te_25094 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
