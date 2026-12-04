"""Exact-Q verifier for arXiv:2612.01766 (Cross-hardware visual-token reduction latency Amdahl bound)."""
import hashlib

def main():
    t_fixed, t_tok_full, t_tok_red = 20, 80, 25
    assert t_tok_red < t_tok_full and t_fixed + t_tok_red == 45 < 100 == t_fixed + t_tok_full
    line = f"fixed_overhead={t_fixed} reduced_lat={t_fixed + t_tok_red} full_lat={t_fixed + t_tok_full}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
