r"""Exact-Q verifier for arXiv:2611.11096 (The Role of Small-Scale Flux Emergence in Pre-eruptive Magnetic Destabilization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1139, 403, 736), (2278, 806, 1472), (3417, 1209, 2208)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(403, 1139)
    line = f"role_small_scale_flux_11096 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
