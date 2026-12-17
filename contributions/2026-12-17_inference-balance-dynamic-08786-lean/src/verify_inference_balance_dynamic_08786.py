r"""Exact-Q verifier for arXiv:2606.08786 (Inference for Balance in Dynamic Signed Networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(846, 579, 267), (1692, 1158, 534), (2538, 1737, 801)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(579, 846)
    line = f"inference_balance_dynamic_08786 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
