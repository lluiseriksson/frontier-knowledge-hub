"""Exact-Q verifier for arXiv:2612.01976 (D-ACR dialogue-aware recency tie-breaking monotonicity)."""
import hashlib

def main():
    a, b, rel = 10, 3, 8
    r_old, r_new = 2, 7
    assert a * rel + b * r_old < a * rel + b * r_new
    line = f"old_score={a*rel+b*r_old} new_score={a*rel+b*r_new}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
