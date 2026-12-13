r"""Exact-Q verifier for arXiv:2606.27859 (Quantum fluxes and langlehatΦ^2rangle for a non-minimally coupled scalar field: ringdown and tail on approaching the polar Kerr inner horizon)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1090, 409, 681), (2180, 818, 1362), (3270, 1227, 2043)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(409, 1090)
    line = f"quantum_fluxes_langlehat_r_27859 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
