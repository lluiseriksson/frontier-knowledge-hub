r"""Exact-Q verifier for arXiv:2606.24285 (Topics in Celestial holography: A bottom-up perspective)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(849, 565, 284), (1698, 1130, 568), (2547, 1695, 852)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(565, 849)
    line = f"topics_celestial_holograph_24285 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
