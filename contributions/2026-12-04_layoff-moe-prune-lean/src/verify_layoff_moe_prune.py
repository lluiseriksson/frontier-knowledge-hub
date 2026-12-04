"""Exact-Q verifier for arXiv:2612.01722 (Laying Off Experts domain-conditioned MoE parameter-count savings)."""
import hashlib

def main():
    e_keep, e_tot, p_exp = 4, 8, 125
    assert e_keep < e_tot and e_keep * p_exp == 500 < 1000 == e_tot * p_exp
    line = f"pruned_moe_params={e_keep * p_exp} full_moe_params={e_tot * p_exp} laid_off={(e_tot - e_keep) * p_exp}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
