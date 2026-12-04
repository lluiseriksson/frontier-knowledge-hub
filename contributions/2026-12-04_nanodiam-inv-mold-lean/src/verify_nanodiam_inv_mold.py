"""Exact-Q verifier for arXiv:2612.00557 (Inverse-mold nanodiamond thin-film linear thickness-growth step)."""
import hashlib

def main():
    t0, n, r = 15, 8, 12
    th_n = t0 + n * r
    th_next = t0 + (n + 1) * r
    assert th_n == 111 and th_next == 123 == th_n + r > th_n
    line = f"seed_nm={t0} cycles={n} rate={r} th_n={th_n} th_next={th_next}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
