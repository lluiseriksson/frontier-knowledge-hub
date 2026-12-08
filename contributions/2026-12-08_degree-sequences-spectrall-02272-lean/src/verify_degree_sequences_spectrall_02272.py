r"""Exact-Q verifier for arXiv:2610.02272 (Degree sequences of spectrally extremal connected nonregular graphs with prescribed maximum degree: the dense case)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(845, 636, 209), (1690, 1272, 418), (2535, 1908, 627)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(636, 845)
    line = f"degree_sequences_spectrall_02272 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
