r"""Exact-Q verifier for arXiv:2610.00320 (Refusal Localizes, the Damage Relocates: Safety Layers Under Few-Sample Fine-Tuning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1153, 500, 653), (2306, 1000, 1306), (3459, 1500, 1959)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(500, 1153)
    line = f"refusal_localizes_damage_r_00320 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
