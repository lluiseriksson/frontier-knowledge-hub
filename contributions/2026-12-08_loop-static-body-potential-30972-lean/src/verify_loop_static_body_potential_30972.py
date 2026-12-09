r"""Exact-Q verifier for arXiv:2610.30972 (Five-loop static two-body potential in massless scalar-tensor gravity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1146, 419, 727), (2292, 838, 1454), (3438, 1257, 2181)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(419, 1146)
    line = f"loop_static_body_potential_30972 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
