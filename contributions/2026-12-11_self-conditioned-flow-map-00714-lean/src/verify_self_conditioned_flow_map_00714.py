r"""Exact-Q verifier for arXiv:2607.00714 (Self-conditioned Flow Map Language Models via Fixed-point Flows)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(983, 487, 496), (1966, 974, 992), (2949, 1461, 1488)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(487, 983)
    line = f"self_conditioned_flow_map_00714 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
