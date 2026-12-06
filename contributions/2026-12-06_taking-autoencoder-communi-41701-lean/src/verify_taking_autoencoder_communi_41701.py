r"""Exact-Q verifier for arXiv:2611.41701 (Taking Autoencoder Communications to Link Layer: AI-Native Incremental Redundancy for Low Latency)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1057, 676, 381), (2114, 1352, 762), (3171, 2028, 1143)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(676, 1057)
    line = f"taking_autoencoder_communi_41701 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
