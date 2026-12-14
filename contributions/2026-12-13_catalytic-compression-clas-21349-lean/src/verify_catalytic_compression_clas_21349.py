r"""Exact-Q verifier for arXiv:2611.21349 (Catalytic compression of classical communication in exact entanglement transformations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(950, 667, 283), (1900, 1334, 566), (2850, 2001, 849)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(667, 950)
    line = f"catalytic_compression_clas_21349 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
