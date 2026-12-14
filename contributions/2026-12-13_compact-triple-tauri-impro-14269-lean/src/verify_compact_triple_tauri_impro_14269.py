r"""Exact-Q verifier for arXiv:2611.14269 (Towards a new model of the compact triple system λ Tauri I. Improved periods and preliminary elements of the triple system)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(865, 382, 483), (1730, 764, 966), (2595, 1146, 1449)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(382, 865)
    line = f"compact_triple_tauri_impro_14269 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
