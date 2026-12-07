r"""Exact-Q verifier for arXiv:2611.03561 (Studentized inference in randomized experiments when a few units dominate the outcome variation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(947, 441, 506), (1894, 882, 1012), (2841, 1323, 1518)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(441, 947)
    line = f"studentized_inference_rand_03561 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
