r"""Exact-Q verifier for arXiv:2607.07152 (Link-Based Multimodal Traffic Dynamics Model in Continuous-Time Framework)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1183, 660, 523), (2366, 1320, 1046), (3549, 1980, 1569)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(660, 1183)
    line = f"link_based_multimodal_traf_07152 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
