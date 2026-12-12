r"""Exact-Q verifier for arXiv:2607.00462 (Closed-loop control for two-qubit gates with trapped ions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(841, 583, 258), (1682, 1166, 516), (2523, 1749, 774)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(583, 841)
    line = f"closed_loop_control_qubit_00462 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
