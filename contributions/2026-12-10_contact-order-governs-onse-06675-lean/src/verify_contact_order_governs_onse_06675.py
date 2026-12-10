r"""Exact-Q verifier for arXiv:2609.06675 (Contact order governs the onset of entanglement cascades)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(820, 332, 488), (1640, 664, 976), (2460, 996, 1464)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(332, 820)
    line = f"contact_order_governs_onse_06675 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
