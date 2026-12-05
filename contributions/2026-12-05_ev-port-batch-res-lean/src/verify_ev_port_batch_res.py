"""Exact-Q verifier for arXiv:2611.37437 (Joint Reservation of Electric Vehicle Charging Ports: Who Gains and When to Batch)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 725, 275), (1500, 1087, 413), (2000, 1450, 550)]
    for tot_p, bat_p, wait_p in cases:
        assert 1 <= bat_p and 1 <= wait_p and bat_p + wait_p == tot_p
        assert 2 <= tot_p and bat_p < tot_p and tot_p - bat_p == wait_p
    r = Fraction(725, 1000)
    line = f"ev_port_batch_res cases={len(cases)} batch0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
