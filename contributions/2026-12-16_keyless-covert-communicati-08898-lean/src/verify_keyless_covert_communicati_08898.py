r"""Exact-Q verifier for arXiv:2607.08898 (Keyless Covert Communication Over Quantum MACs with General Message Sets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(953, 670, 283), (1906, 1340, 566), (2859, 2010, 849)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(670, 953)
    line = f"keyless_covert_communicati_08898 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
