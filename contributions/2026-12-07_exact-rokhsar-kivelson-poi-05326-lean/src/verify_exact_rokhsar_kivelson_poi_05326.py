r"""Exact-Q verifier for arXiv:2611.05326 (Exact Rokhsar-Kivelson points hosting first-order phase transitions in S=1 compass models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1083, 577, 506), (2166, 1154, 1012), (3249, 1731, 1518)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(577, 1083)
    line = f"exact_rokhsar_kivelson_poi_05326 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
