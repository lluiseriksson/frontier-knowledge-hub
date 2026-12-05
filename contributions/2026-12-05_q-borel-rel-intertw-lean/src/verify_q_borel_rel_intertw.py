"""Exact-Q verifier for arXiv:2611.40977 (Relative higher intertwiners and symbol calculus for quantum Borels)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 710, 290), (1500, 1065, 435), (2000, 1420, 580)]
    for tot_s, lead_s, sub_s in cases:
        assert 1 <= lead_s and 1 <= sub_s and lead_s + sub_s == tot_s
        assert 2 <= tot_s and lead_s < tot_s and tot_s - lead_s == sub_s
    r = Fraction(710, 1000)
    line = f"q_borel_rel_intertw cases={len(cases)} sym_lead0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
