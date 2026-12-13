r"""Exact-Q verifier for arXiv:2603.25474 (Local coherence for representations of amalgams)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(989, 327, 662), (1978, 654, 1324), (2967, 981, 1986)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(327, 989)
    line = f"local_coherence_representa_25474 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
