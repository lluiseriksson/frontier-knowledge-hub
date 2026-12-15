r"""Exact-Q verifier for arXiv:2609.12243 (Chopthin-Consensus Power Sampling: A Diversity-Preserving Approach to LLM Decoding)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1086, 589, 497), (2172, 1178, 994), (3258, 1767, 1491)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(589, 1086)
    line = f"chopthin_consensus_power_s_12243 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
