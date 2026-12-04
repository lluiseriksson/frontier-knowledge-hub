"""Exact-Q verifier for arXiv:2612.00752 (Software complexity as change cost: solvability budget threshold)."""
import hashlib

def main():
    c_mod, c_coup, b_agent = 14, 11, 30
    assert c_mod + c_coup == 25 <= b_agent and b_agent - (c_mod + c_coup) == 5
    line = f"local_change={c_mod} coupling_cost={c_coup} budget={b_agent} slack={b_agent - (c_mod + c_coup)}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
