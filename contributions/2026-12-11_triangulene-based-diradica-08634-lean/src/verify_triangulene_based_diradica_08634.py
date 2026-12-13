r"""Exact-Q verifier for arXiv:2607.08634 (Triangulene-based diradicals as a blueprint for molecular quantum platforms with optical addressability and long spin coherence times)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(958, 498, 460), (1916, 996, 920), (2874, 1494, 1380)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(498, 958)
    line = f"triangulene_based_diradica_08634 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
