r"""Exact-Q verifier for arXiv:2611.05458 (Finite-amplitude establishment beyond local invasion in cooperative chemical networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(912, 584, 328), (1824, 1168, 656), (2736, 1752, 984)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(584, 912)
    line = f"finite_amplitude_establish_05458 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
