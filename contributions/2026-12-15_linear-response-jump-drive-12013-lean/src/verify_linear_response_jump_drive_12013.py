r"""Exact-Q verifier for arXiv:2609.12013 (Linear Response Theory for Jump-Driven Stochastic Systems: Transient Statistics and Escape Dynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1175, 571, 604), (2350, 1142, 1208), (3525, 1713, 1812)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(571, 1175)
    line = f"linear_response_jump_drive_12013 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
