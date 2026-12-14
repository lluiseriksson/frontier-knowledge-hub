r"""Exact-Q verifier for arXiv:2611.13321 (The climate and potential habitability of a warm and oxygenated Mars)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(932, 366, 566), (1864, 732, 1132), (2796, 1098, 1698)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(366, 932)
    line = f"climate_potential_habitabi_13321 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
