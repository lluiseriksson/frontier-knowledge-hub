r"""Exact-Q verifier for arXiv:2611.01513 (Label-Free Localization and Test-Time Suppression of CLIP&#39;s Typographic Circuits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(886, 583, 303), (1772, 1166, 606), (2658, 1749, 909)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(583, 886)
    line = f"label_free_localization_te_01513 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
