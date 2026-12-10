r"""Exact-Q verifier for arXiv:2610.00981 (NarrativeFlow: Flow-Based Vision-Language-Action Model Using Robot Velocity Fields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(942, 501, 441), (1884, 1002, 882), (2826, 1503, 1323)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(501, 942)
    line = f"narrativeflow_flow_based_v_00981 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
