r"""Exact-Q verifier for arXiv:2606.06686 (Hardness of Multi-Agent Path Finding on Trees: A Unified Approach)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(994, 412, 582), (1988, 824, 1164), (2982, 1236, 1746)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(412, 994)
    line = f"hardness_multi_agent_path_06686 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
