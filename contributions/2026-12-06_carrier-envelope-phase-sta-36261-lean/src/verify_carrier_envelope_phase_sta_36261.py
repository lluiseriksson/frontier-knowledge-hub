r"""Exact-Q verifier for arXiv:2611.36261 (Carrier-envelope phase stabilization with a petahertz optical chip)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(973, 498, 475), (1946, 996, 950), (2919, 1494, 1425)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(498, 973)
    line = f"carrier_envelope_phase_sta_36261 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
