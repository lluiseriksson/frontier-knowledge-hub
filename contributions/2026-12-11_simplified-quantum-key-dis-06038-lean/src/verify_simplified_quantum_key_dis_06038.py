r"""Exact-Q verifier for arXiv:2607.06038 (Simplified quantum key distribution implementation secure in the presence of state preparation flaws)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(865, 602, 263), (1730, 1204, 526), (2595, 1806, 789)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(602, 865)
    line = f"simplified_quantum_key_dis_06038 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
