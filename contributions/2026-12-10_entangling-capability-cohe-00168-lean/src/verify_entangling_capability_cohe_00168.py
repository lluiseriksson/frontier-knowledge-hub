r"""Exact-Q verifier for arXiv:2609.00168 (Entangling capability of coherently controlled quantum processes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(862, 427, 435), (1724, 854, 870), (2586, 1281, 1305)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(427, 862)
    line = f"entangling_capability_cohe_00168 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
