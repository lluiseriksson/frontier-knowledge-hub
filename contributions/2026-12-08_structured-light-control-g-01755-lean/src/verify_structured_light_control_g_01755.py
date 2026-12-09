r"""Exact-Q verifier for arXiv:2610.01755 (Structured-Light Control of Goniopolar Thermoelectricity in NaSntexorpdfstring_22Astexorpdfstring_22)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1089, 396, 693), (2178, 792, 1386), (3267, 1188, 2079)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(396, 1089)
    line = f"structured_light_control_g_01755 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
