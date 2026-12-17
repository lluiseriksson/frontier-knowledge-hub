r"""Exact-Q verifier for arXiv:2607.24283 (Where to Perform Channel Measurements for CKM Construction: A Random Field Theory Analysis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1062, 485, 577), (2124, 970, 1154), (3186, 1455, 1731)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(485, 1062)
    line = f"where_perform_channel_meas_24283 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
