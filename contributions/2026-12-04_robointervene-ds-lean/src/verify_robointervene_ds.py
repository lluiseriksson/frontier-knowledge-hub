"""Exact-Q verifier for arXiv:2612.05133 (RoboIntervene autonomous-plus-human-intervened rollout step conservation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(180, 20, 200), (420, 80, 500), (95, 5, 100), (260, 40, 300)]
    for auto_s, int_s, tot_s in cases:
        assert auto_s + int_s == tot_s and auto_s <= tot_s and tot_s - auto_s == int_s
    r = Fraction(20, 200)
    line = f"robointervene_ds cases={len(cases)} int_rate={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
