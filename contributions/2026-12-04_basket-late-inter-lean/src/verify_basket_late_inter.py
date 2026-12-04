"""Exact-Q verifier for arXiv:2612.01323 (Tailored late-interaction basket completion item-pair scoring cost)."""
import hashlib

def main():
    n_basket, n_cand = 8, 50
    cost_late = n_basket + n_cand
    cost_cross = n_basket * n_cand
    assert cost_late == 58 < 400 == cost_cross
    line = f"late_encode={cost_late} full_cross_encode={cost_cross}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
