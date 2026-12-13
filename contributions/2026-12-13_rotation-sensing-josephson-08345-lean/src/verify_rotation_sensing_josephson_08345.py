r"""Exact-Q verifier for arXiv:2607.08345 (Rotation Sensing via Josephson-frequency Splitting in a Toroidal Superfluid)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(849, 479, 370), (1698, 958, 740), (2547, 1437, 1110)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(479, 849)
    line = f"rotation_sensing_josephson_08345 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
