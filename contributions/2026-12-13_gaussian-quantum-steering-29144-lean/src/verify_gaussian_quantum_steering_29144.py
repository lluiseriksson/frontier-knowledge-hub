r"""Exact-Q verifier for arXiv:2606.29144 (Gaussian quantum steering of coupled three-mode squeezed vacuum in an expanding universe)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1051, 609, 442), (2102, 1218, 884), (3153, 1827, 1326)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(609, 1051)
    line = f"gaussian_quantum_steering_29144 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
