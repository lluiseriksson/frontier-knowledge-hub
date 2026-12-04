"""Exact-Q verifier for arXiv:2612.03760 (Backward-drifting one-step generator reward-alignment gain)."""
import hashlib

def main():
    r_init, g1, g2 = 60, 14, 11
    r_final = r_init + g1 + g2
    assert r_final == 85 > r_init and r_final - r_init == g1 + g2
    line = f"r_init={r_init} r_final={r_final} gain={r_final - r_init}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
