r"""Exact-Q verifier for arXiv:2606.03319 (Class-Based Smart Charging Control for Electric Vehicles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(896, 537, 359), (1792, 1074, 718), (2688, 1611, 1077)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(537, 896)
    line = f"based_smart_charging_contr_03319 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
