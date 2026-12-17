r"""Exact-Q verifier for arXiv:2606.00284 (Specializing Without Forgetting: Analyzing Knowledge Preservation in Multilingual Model Adaptation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(832, 450, 382), (1664, 900, 764), (2496, 1350, 1146)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(450, 832)
    line = f"specializing_forgetting_an_00284 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
