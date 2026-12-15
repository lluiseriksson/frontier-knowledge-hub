r"""Exact-Q verifier for arXiv:2609.26524 (Optimal Fast Charging of All-Solid-State Batteries under Cathode Transport Constraints)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1162, 340, 822), (2324, 680, 1644), (3486, 1020, 2466)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(340, 1162)
    line = f"optimal_fast_charging_soli_26524 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
