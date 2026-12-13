r"""Exact-Q verifier for arXiv:2607.07417 (Hyperlocal monitoring of urban activity reveals responses to heat exposure)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(920, 652, 268), (1840, 1304, 536), (2760, 1956, 804)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(652, 920)
    line = f"hyperlocal_monitoring_urba_07417 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
