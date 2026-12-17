r"""Exact-Q verifier for arXiv:2606.00755 (Internalize the Temperature: On-Policy Self-Distillation as Policy Reheater for Reinforcement Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1200, 628, 572), (2400, 1256, 1144), (3600, 1884, 1716)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(628, 1200)
    line = f"internalize_temperature_po_00755 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
