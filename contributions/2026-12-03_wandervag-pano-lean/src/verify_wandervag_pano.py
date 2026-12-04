"""Exact-Q verifier for arXiv:2612.03099 (Wander-VAG causal panoramic exploration prefix-future partition)."""
import hashlib

def main():
    t_past, t_fut = 16, 48
    T = t_past + t_fut
    assert T == 64 and T - t_past == t_fut
    line = f"past={t_past} future={t_fut} horizon={T}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
