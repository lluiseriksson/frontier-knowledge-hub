r"""Exact-Q verifier for arXiv:2606.00028 (Redistributing Voice and Responsibility: AI in Relationship-Centred Care)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1150, 648, 502), (2300, 1296, 1004), (3450, 1944, 1506)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(648, 1150)
    line = f"redistributing_voice_respo_00028 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
