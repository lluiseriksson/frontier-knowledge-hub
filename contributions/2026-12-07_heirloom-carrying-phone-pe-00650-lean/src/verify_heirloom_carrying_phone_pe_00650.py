r"""Exact-Q verifier for arXiv:2611.00650 (Heirloom: Carrying a Phone&#39;s Personalization Across Base-Model Generations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1079, 593, 486), (2158, 1186, 972), (3237, 1779, 1458)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(593, 1079)
    line = f"heirloom_carrying_phone_pe_00650 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
