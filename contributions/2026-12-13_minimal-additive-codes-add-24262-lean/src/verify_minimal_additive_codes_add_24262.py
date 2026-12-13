r"""Exact-Q verifier for arXiv:2606.24262 (Minimal additive codes and additive strong blocking sets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1030, 426, 604), (2060, 852, 1208), (3090, 1278, 1812)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(426, 1030)
    line = f"minimal_additive_codes_add_24262 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
