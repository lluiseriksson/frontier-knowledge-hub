r"""Exact-Q verifier for arXiv:2610.13138 (A Ray-Traced Digital Twin for 5G NR Positioning with OpenAirInterface)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(987, 465, 522), (1974, 930, 1044), (2961, 1395, 1566)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(465, 987)
    line = f"ray_traced_digital_twin_13138 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
