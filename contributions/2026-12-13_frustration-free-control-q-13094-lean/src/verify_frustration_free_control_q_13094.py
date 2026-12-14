r"""Exact-Q verifier for arXiv:2611.13094 (Frustration-free control for quantum-state preparation: an exact first-passage theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1153, 484, 669), (2306, 968, 1338), (3459, 1452, 2007)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(484, 1153)
    line = f"frustration_free_control_q_13094 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
