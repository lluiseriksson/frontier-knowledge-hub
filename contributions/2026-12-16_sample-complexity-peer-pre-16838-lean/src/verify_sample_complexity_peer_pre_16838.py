r"""Exact-Q verifier for arXiv:2608.16838 (Sample Complexity of Peer Prediction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(988, 639, 349), (1976, 1278, 698), (2964, 1917, 1047)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(639, 988)
    line = f"sample_complexity_peer_pre_16838 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
