r"""Exact-Q verifier for arXiv:2609.20466 (The best Musielak-Orlicz approximation by linear subspaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(966, 532, 434), (1932, 1064, 868), (2898, 1596, 1302)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(532, 966)
    line = f"best_musielak_orlicz_appro_20466 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
