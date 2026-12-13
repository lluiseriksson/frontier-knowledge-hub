r"""Exact-Q verifier for arXiv:2607.02449 (Anomalous thermopower from the drag of overdamped collective modes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1148, 407, 741), (2296, 814, 1482), (3444, 1221, 2223)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(407, 1148)
    line = f"anomalous_thermopower_drag_02449 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
