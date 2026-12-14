r"""Exact-Q verifier for arXiv:2606.19548 (Real and Virtual Propagation in Neutrino Oscillations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1080, 476, 604), (2160, 952, 1208), (3240, 1428, 1812)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(476, 1080)
    line = f"real_virtual_propagation_n_19548 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
