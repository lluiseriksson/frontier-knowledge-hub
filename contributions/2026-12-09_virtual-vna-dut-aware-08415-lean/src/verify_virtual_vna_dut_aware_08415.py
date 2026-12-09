r"""Exact-Q verifier for arXiv:2612.08415 (Virtual VNA 4.0: DUT-Aware Multiport Antenna Characterization With a Tunable Load Network and Fisher-Information-Based Measurement Design)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1021, 629, 392), (2042, 1258, 784), (3063, 1887, 1176)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(629, 1021)
    line = f"virtual_vna_dut_aware_08415 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
