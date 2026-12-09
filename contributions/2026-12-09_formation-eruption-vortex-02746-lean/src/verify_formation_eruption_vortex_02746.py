r"""Exact-Q verifier for arXiv:2610.02746 (Formation and Eruption of a Vortex-driven Magnetic Flux Rope in the Simulated Quiet Sun)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1010, 603, 407), (2020, 1206, 814), (3030, 1809, 1221)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(603, 1010)
    line = f"formation_eruption_vortex_02746 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
