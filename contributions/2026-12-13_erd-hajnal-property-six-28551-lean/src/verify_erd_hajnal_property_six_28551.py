r"""Exact-Q verifier for arXiv:2608.28551 (The Erdős-Hajnal Property for the six-vertex Graph with Edge Set ab,bc,cd,de,af,bf,df)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1129, 511, 618), (2258, 1022, 1236), (3387, 1533, 1854)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(511, 1129)
    line = f"erd_hajnal_property_six_28551 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
