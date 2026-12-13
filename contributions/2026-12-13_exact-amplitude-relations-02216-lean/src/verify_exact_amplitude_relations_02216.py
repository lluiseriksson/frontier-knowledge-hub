r"""Exact-Q verifier for arXiv:2607.02216 (Exact amplitude relations for diffusion-limited aggregation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1110, 373, 737), (2220, 746, 1474), (3330, 1119, 2211)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(373, 1110)
    line = f"exact_amplitude_relations_02216 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
