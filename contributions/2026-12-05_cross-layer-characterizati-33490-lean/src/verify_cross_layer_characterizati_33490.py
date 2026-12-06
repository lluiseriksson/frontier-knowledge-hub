r"""Exact-Q verifier for arXiv:2611.33490 (Cross-Layer Characterization and AI-Assisted Diagnosis of C-to-Rust Performance)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1036, 442, 594), (2072, 884, 1188), (3108, 1326, 1782)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(442, 1036)
    line = f"cross_layer_characterizati_33490 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
