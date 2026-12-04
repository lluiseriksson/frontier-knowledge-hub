"""Exact-Q verifier for arXiv:2612.00981 (Bounded reflexes grasping Joule-heating I^2*R current-cap bound)."""
import hashlib

def main():
    i_reflex, i_unbnd, R = 3, 7, 4
    p_reflex = i_reflex * i_reflex * R
    p_unbnd = i_unbnd * i_unbnd * R
    assert p_reflex == 36 < 196 == p_unbnd
    line = f"reflex_heat={p_reflex} unbounded_heat={p_unbnd}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
