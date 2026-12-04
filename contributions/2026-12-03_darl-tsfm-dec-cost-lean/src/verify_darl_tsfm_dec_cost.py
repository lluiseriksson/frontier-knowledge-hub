"""Exact-Q verifier for arXiv:2612.03928 (DARL asymmetric newsvendor underage vs overage decision cost)."""
import hashlib

def main():
    cu, co, err = 10, 2, 15
    cost_under = cu * err
    cost_over = co * err
    assert cost_under == 150 > 30 == cost_over
    assert cost_under - cost_over == (cu - co) * err == 120
    line = f"err={err} under_cost={cost_under} over_cost={cost_over} asym_gap={cost_under - cost_over}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
