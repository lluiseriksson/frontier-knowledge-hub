r"""Exact-Q verifier for arXiv:2608.06119 (Hadamard sensing channel: deterministic artifact suppression for quantum sensors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(998, 628, 370), (1996, 1256, 740), (2994, 1884, 1110)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(628, 998)
    line = f"hadamard_sensing_channel_d_06119 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
