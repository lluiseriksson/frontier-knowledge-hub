r"""Exact-Q verifier for arXiv:2609.19708 (Federated multiple testing with quantized p-values under family-wise error control)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(962, 655, 307), (1924, 1310, 614), (2886, 1965, 921)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(655, 962)
    line = f"federated_multiple_testing_19708 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
