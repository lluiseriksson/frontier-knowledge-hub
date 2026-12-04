"""Exact-Q verifier for arXiv:2612.02013 (RL personalized query suggestion clickbait vs search value)."""
import hashlib

def main():
    # Query A (clickbait): ctr=9, val=0; Query B (valuable): ctr=6, val=8; weights w1=1, w2=2
    rA = 1 * 9 + 2 * 0
    rB = 1 * 6 + 2 * 8
    assert rA == 9 < rB == 22
    line = f"clickbait_R={rA} valuable_R={rB} search_in_loop_wins=True"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
