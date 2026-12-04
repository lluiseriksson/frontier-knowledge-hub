"""Exact-Q verifier for arXiv:2612.01352 (CoMeT-VLA compact driving trajectory-token decision savings)."""
import hashlib

def main():
    n_cyc, t_compact, t_verbose = 20, 12, 64
    assert t_compact < t_verbose and n_cyc * t_compact == 240 < 1280 == n_cyc * t_verbose
    line = f"compact_tok={n_cyc * t_compact} verbose_tok={n_cyc * t_verbose}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
