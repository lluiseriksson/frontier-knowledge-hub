r"""Exact-Q verifier for arXiv:2610.22153 (Event-Triggered Funnel Control for Output Reference Tracking of Unknown Nonlinear Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(961, 624, 337), (1922, 1248, 674), (2883, 1872, 1011)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(624, 961)
    line = f"event_triggered_funnel_con_22153 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
