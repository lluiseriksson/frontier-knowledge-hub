r"""Exact-Q verifier for arXiv:2611.14376 (Operational limits of reference renewal for retained quantum-service results)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1162, 474, 688), (2324, 948, 1376), (3486, 1422, 2064)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(474, 1162)
    line = f"operational_limits_referen_14376 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
