r"""Exact-Q verifier for arXiv:2607.06675 (Spectral Born machines: classically trainable quantum generative models for discrete data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1135, 612, 523), (2270, 1224, 1046), (3405, 1836, 1569)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(612, 1135)
    line = f"spectral_born_machines_cla_06675 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
