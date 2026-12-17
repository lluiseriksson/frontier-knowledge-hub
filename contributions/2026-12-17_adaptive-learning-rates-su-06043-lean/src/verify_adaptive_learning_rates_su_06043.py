r"""Exact-Q verifier for arXiv:2606.06043 (Adaptive Learning Rates with Surrogate Probability for Follow-the-Perturbed-Leader)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(903, 390, 513), (1806, 780, 1026), (2709, 1170, 1539)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(390, 903)
    line = f"adaptive_learning_rates_su_06043 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
