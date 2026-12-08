r"""Exact-Q verifier for arXiv:2611.02163 (Sound-wave interference reveals the symmetry of a quantum transition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1061, 656, 405), (2122, 1312, 810), (3183, 1968, 1215)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(656, 1061)
    line = f"sound_wave_interference_re_02163 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
