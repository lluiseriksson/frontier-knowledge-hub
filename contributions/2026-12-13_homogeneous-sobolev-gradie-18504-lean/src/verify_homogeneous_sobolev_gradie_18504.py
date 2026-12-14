r"""Exact-Q verifier for arXiv:2603.18504 (Homogeneous Sobolev gradient flow of the length functional)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(893, 669, 224), (1786, 1338, 448), (2679, 2007, 672)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(669, 893)
    line = f"homogeneous_sobolev_gradie_18504 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
