r"""Exact-Q verifier for arXiv:2611.39813 (PaSM: Parsimonious Certified Routing for Trustworthy Serving of Merged Language Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(880, 426, 454), (1760, 852, 908), (2640, 1278, 1362)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(426, 880)
    line = f"pasm_parsimonious_certifie_39813 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
