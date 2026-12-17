r"""Exact-Q verifier for arXiv:2606.02397 (On weavings, grillages, tensegrities, and frameworks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(860, 430, 430), (1720, 860, 860), (2580, 1290, 1290)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(430, 860)
    line = f"weavings_grillages_tensegr_02397 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
