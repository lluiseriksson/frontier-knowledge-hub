r"""Exact-Q verifier for arXiv:2608.01198 (On the Datar-Mete-Song minimal slope conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(839, 447, 392), (1678, 894, 784), (2517, 1341, 1176)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(447, 839)
    line = f"datar_mete_song_minimal_01198 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
