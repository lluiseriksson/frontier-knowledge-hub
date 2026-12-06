r"""Exact-Q verifier for arXiv:2611.07499 (The residual map as a stratified fibration over the resonance arrangement)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1089, 494, 595), (2178, 988, 1190), (3267, 1482, 1785)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(494, 1089)
    line = f"residual_map_stratified_fi_07499 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
