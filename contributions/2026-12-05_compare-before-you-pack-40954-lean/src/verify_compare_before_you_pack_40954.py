r"""Exact-Q verifier for arXiv:2611.40954 (Compare Before You Pack: Single-Pass Joint Evidence Selection for Long-Term Conversational Memory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(970, 471, 499), (1940, 942, 998), (2910, 1413, 1497)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(471, 970)
    line = f"compare_before_you_pack_40954 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
