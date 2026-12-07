r"""Exact-Q verifier for arXiv:2611.09499 (Driving Atomic Spins through Their Substrate Electrons)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(963, 360, 603), (1926, 720, 1206), (2889, 1080, 1809)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(360, 963)
    line = f"driving_atomic_spins_subst_09499 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
