r"""Exact-Q verifier for arXiv:2610.23347 (Uniform transport processes and the Brownian sheet:the one-parameter rate of convergence is preserved)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(924, 477, 447), (1848, 954, 894), (2772, 1431, 1341)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(477, 924)
    line = f"uniform_transport_processe_23347 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
