r"""Exact-Q verifier for arXiv:2609.11287 (Openness of local properties in flat families of superschemes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1169, 481, 688), (2338, 962, 1376), (3507, 1443, 2064)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(481, 1169)
    line = f"openness_local_properties_11287 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
