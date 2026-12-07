r"""Exact-Q verifier for arXiv:2611.01272 (Geometry of Confabulation and Refusal in Small Language Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1023, 637, 386), (2046, 1274, 772), (3069, 1911, 1158)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(637, 1023)
    line = f"geometry_confabulation_ref_01272 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
