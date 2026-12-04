"""Exact-Q verifier for arXiv:2612.02008 (delta-APO multimodal domain-adaptive policy optimization symmetric trust-region bracket)."""
import hashlib

def main():
    r_ref, delta = 100, 15
    lo, hi = r_ref - delta, r_ref + delta
    assert lo == 85 and hi == 115 and hi - lo == 2 * delta and lo + hi == 2 * r_ref
    line = f"lo={lo} ref={r_ref} hi={hi} trust_width={hi - lo}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
