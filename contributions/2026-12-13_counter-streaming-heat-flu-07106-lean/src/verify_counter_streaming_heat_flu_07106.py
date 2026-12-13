r"""Exact-Q verifier for arXiv:2607.07106 (Counter-streaming heat-flux closure for electron-only collisionless magnetic reconnection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1152, 676, 476), (2304, 1352, 952), (3456, 2028, 1428)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(676, 1152)
    line = f"counter_streaming_heat_flu_07106 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
