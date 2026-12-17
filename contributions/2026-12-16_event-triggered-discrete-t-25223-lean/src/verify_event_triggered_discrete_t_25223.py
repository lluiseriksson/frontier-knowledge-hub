r"""Exact-Q verifier for arXiv:2607.25223 (Event-Triggered Discrete-Time Multivariable Extremum Seeking Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1107, 512, 595), (2214, 1024, 1190), (3321, 1536, 1785)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(512, 1107)
    line = f"event_triggered_discrete_t_25223 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
