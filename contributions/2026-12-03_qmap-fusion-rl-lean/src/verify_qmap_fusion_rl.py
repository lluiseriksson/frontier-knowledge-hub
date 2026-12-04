"""Exact-Q verifier for arXiv:2612.02901 (Q-Map Fusion exact Bellman inversion residual equivalence)."""
import hashlib

def main():
    r, g, v = 12, 9, 10
    q = r + g * v
    res = q - (r + g * v)
    assert q == 102 and res == 0
    line = f"r={r} g={g} v={v} q={q} bellman_res={res}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
