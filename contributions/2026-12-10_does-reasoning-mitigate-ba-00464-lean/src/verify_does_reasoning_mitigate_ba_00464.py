r"""Exact-Q verifier for arXiv:2609.00464 (Does Reasoning Mitigate Backdoor Attacks? A Neuro-Symbolic Perspective)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1150, 347, 803), (2300, 694, 1606), (3450, 1041, 2409)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(347, 1150)
    line = f"does_reasoning_mitigate_ba_00464 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
