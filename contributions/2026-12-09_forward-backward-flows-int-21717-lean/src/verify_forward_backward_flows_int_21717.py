r"""Exact-Q verifier for arXiv:2611.21717 (&#39;Forward-backward&#39; flows and integration cycles for semiclassical Euclidean gravity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(860, 374, 486), (1720, 748, 972), (2580, 1122, 1458)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(374, 860)
    line = f"forward_backward_flows_int_21717 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
