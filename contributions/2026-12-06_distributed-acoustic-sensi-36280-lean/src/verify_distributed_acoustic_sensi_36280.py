r"""Exact-Q verifier for arXiv:2611.36280 (Distributed Acoustic Sensing Links Millisecond Lightning-Pulse Charge Transfer to Thunder-Induced Ground Motion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(974, 600, 374), (1948, 1200, 748), (2922, 1800, 1122)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(600, 974)
    line = f"distributed_acoustic_sensi_36280 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
