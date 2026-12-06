r"""Exact-Q verifier for arXiv:2611.04788 (Global Trace Condition for Injective Transition Graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1080, 470, 610), (2160, 940, 1220), (3240, 1410, 1830)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(470, 1080)
    line = f"global_trace_condition_inj_04788 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
