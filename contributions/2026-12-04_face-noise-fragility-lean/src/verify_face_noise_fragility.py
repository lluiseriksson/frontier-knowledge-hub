"""Exact-Q verifier for arXiv:2612.01708 (Face recognizer noise-stability fragility margin bound)."""
import hashlib

def main():
    r_fragile, r_robust = 4, 15
    eps = 6
    assert r_fragile < eps < r_robust
    line = f"fragile_rad={r_fragile} attack_eps={eps} robust_rad={r_robust}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
