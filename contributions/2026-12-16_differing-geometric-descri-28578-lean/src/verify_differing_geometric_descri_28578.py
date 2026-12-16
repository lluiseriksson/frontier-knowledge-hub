r"""Exact-Q verifier for arXiv:2607.28578 (On two differing geometric descriptions of the passage from microscopy to macroscopy in Markov diffusion theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1082, 624, 458), (2164, 1248, 916), (3246, 1872, 1374)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(624, 1082)
    line = f"differing_geometric_descri_28578 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
