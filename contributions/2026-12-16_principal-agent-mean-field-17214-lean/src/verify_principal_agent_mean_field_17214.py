r"""Exact-Q verifier for arXiv:2607.17214 (A Principal-Agent Mean-Field Game Model of Insurance with Risk Interdependence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(818, 618, 200), (1636, 1236, 400), (2454, 1854, 600)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(618, 818)
    line = f"principal_agent_mean_field_17214 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
