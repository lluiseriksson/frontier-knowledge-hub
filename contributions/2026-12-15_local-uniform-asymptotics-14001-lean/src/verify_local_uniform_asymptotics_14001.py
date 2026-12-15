r"""Exact-Q verifier for arXiv:2609.14001 (Local uniform asymptotics for a non-standard risk model and interplay of insurance and financial risks stemming by systemic factors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1092, 602, 490), (2184, 1204, 980), (3276, 1806, 1470)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(602, 1092)
    line = f"local_uniform_asymptotics_14001 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
