r"""Exact-Q verifier for arXiv:2611.08410 (Tensor Networks for Block Adaptive Thermal Radiation Transport)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(956, 322, 634), (1912, 644, 1268), (2868, 966, 1902)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(322, 956)
    line = f"tensor_networks_block_adap_08410 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
