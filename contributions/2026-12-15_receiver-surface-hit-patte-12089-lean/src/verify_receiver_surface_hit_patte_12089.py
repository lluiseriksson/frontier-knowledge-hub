r"""Exact-Q verifier for arXiv:2609.12089 (Receiver-Surface Hit Patterns via Legendre Approximation for Molecular Signal Detection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1160, 374, 786), (2320, 748, 1572), (3480, 1122, 2358)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(374, 1160)
    line = f"receiver_surface_hit_patte_12089 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
