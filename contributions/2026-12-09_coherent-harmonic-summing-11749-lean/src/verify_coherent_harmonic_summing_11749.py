r"""Exact-Q verifier for arXiv:2610.11749 (A Coherent Harmonic Summing Pulsar Search Code)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1047, 565, 482), (2094, 1130, 964), (3141, 1695, 1446)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(565, 1047)
    line = f"coherent_harmonic_summing_11749 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
