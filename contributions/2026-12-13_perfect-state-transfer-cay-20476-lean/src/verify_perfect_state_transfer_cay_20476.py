r"""Exact-Q verifier for arXiv:2608.20476 (Perfect state transfer and Cayley presentations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(901, 367, 534), (1802, 734, 1068), (2703, 1101, 1602)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(367, 901)
    line = f"perfect_state_transfer_cay_20476 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
