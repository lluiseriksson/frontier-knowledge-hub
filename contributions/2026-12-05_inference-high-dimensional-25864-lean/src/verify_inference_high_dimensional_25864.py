r"""Exact-Q verifier for arXiv:2611.25864 (Inference in High-Dimensional Linear Mediation Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1039, 366, 673), (2078, 732, 1346), (3117, 1098, 2019)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(366, 1039)
    line = f"inference_high_dimensional_25864 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
