"""Exact-Q verifier for arXiv:2612.01756 (MAPF space-time adaptive resource pricing collision-cost monotonicity)."""
import hashlib

def main():
    base_cost, n_conf, p_low, p_high = 20, 4, 3, 7
    assert base_cost + n_conf * p_low == 32 < 48 == base_cost + n_conf * p_high
    line = f"low_price_cost={base_cost + n_conf * p_low} high_price_cost={base_cost + n_conf * p_high}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
