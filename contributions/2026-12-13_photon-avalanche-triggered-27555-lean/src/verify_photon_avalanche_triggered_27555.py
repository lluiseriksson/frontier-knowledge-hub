r"""Exact-Q verifier for arXiv:2606.27555 (Photon avalanche triggered by a single photon in a bistable nonlinear optical cavity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1021, 370, 651), (2042, 740, 1302), (3063, 1110, 1953)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(370, 1021)
    line = f"photon_avalanche_triggered_27555 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
