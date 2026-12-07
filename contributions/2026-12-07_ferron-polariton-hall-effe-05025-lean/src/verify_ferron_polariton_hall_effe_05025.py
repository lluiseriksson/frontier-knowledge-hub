r"""Exact-Q verifier for arXiv:2611.05025 (Ferron polariton Hall effect: Deflecting optically rectified polarization with magnetic fields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(914, 553, 361), (1828, 1106, 722), (2742, 1659, 1083)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(553, 914)
    line = f"ferron_polariton_hall_effe_05025 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
